"""Record one unassisted response per task/model using the installed Codex CLI."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
MODELS = ['gpt-6.2-astra', 'gpt-6.2-sol']
DEFAULT_CLI = 'codex'


def extract_files(text, destination, expected):
    text = text.strip()
    if text.startswith('```') and text.endswith('```'):
        text = text.split('\n', 1)[1].rsplit('\n', 1)[0]
    obj = json.loads(text)
    files = obj['files']
    if len(files) != 1 or files[0]['path'] != expected:
        raise ValueError('Expected exactly one output file: ' + expected)
    (destination / expected).write_text(files[0]['content'])


def run(model, prompt_path):
    task = prompt_path.stem
    target = ROOT / 'results' / model / task
    target.mkdir(parents=True, exist_ok=True)
    if (target / 'run.json').exists():
        print('SKIP existing run:', model, task, flush=True)
        return
    prompt = prompt_path.read_text()
    expected = {'01-cart': 'solution.py', '02-ledger': 'answer.json', '03-interface': 'index.html'}[task]
    cli = os.environ.get('BENCH_CODEX_BIN', DEFAULT_CLI)
    version = subprocess.check_output([cli,'--version'],text=True).strip()
    cmd = [cli, 'exec', '--ignore-user-config', '--ignore-rules', '--ephemeral',
           '--skip-git-repo-check', '--sandbox', 'read-only', '--model', model,
           '--color', 'never', '--json', '--output-last-message', str(target / 'response.txt'),
           '-c', 'model_reasoning_effort="medium"', '-c', 'web_search="disabled"',
           '-c', 'project_doc_max_bytes=0']
    for feature in ['shell_tool', 'unified_exec', 'apps', 'plugins', 'multi_agent',
                    'browser_use', 'browser_use_external', 'computer_use', 'in_app_browser',
                    'image_generation', 'hooks', 'memories', 'goals', 'workspace_dependencies']:
        cmd += ['--disable', feature]
    cmd += ['-']
    start = time.perf_counter()
    with tempfile.TemporaryDirectory(prefix='model-comparison-') as cwd:
        with (target / 'events.jsonl').open('w') as stdout, (target / 'stderr.log').open('w') as stderr:
            try:
                completed = subprocess.run(cmd, input=prompt, text=True, stdout=stdout, stderr=stderr,
                                           cwd=cwd, timeout=300)
                exit_code = completed.returncode
            except subprocess.TimeoutExpired:
                exit_code = 124
    record = {'model_requested': model, 'task': task, 'reasoning_effort': 'medium',
              'transport': 'Codex CLI', 'client_version':version, 'response_mode': 'single unassisted response',
              'prompt_sha256': hashlib.sha256(prompt.encode()).hexdigest(),
              'elapsed_seconds': round(time.perf_counter()-start, 3), 'exit_code': exit_code,
              'status': 'failed', 'usage': None, 'tool_items': []}
    for line in (target / 'events.jsonl').read_text().splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get('type') == 'turn.completed':
            record['usage'] = event.get('usage')
        item = event.get('item', {})
        if item.get('type') in ['command_execution', 'mcp_tool_call', 'web_search', 'file_change']:
            record['tool_items'].append(item.get('type'))
    try:
        if exit_code != 0:
            raise RuntimeError('Codex returned nonzero exit status')
        if record['tool_items']:
            raise RuntimeError('Unassisted test invalidated by tool use')
        extract_files((target / 'response.txt').read_text(), target, expected)
        record['status'] = 'completed'
    except Exception as error:
        record['error'] = str(error)
    (target / 'run.json').write_text(json.dumps(record, indent=2))
    print(json.dumps(record), flush=True)
    if exit_code != 0:
        raise SystemExit('Client/access failure. Stopped; diagnose before further requests.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--model', choices=MODELS)
    parser.add_argument('--task', choices=['01-cart', '02-ledger', '03-interface'])
    args = parser.parse_args()
    # Alternate the model running first across tasks to reduce simple order effects.
    for i, prompt_path in enumerate(sorted((ROOT / 'prompts').glob('*.txt'))):
        if args.task and prompt_path.stem != args.task:
            continue
        order = [args.model] if args.model else (MODELS if i % 2 == 0 else MODELS[::-1])
        for model in order:
            print('RUN:', model, prompt_path.stem, flush=True)
            run(model, prompt_path)
