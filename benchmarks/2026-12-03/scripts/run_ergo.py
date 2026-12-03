"""Record one bounded, unassisted Ergo response per task; dry-run by default."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import sys
import time
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
HELPERS = ROOT.parents[1] / 'amazon-ergo-codex-kit/skill/amazon-ergo-setup/scripts'
sys.path.insert(0, str(HELPERS))
from ergo_common import load_profile
from run_gpt import extract_files

TASKS = {'01-cart': 'solution.py', '02-ledger': 'answer.json', '03-interface': 'index.html'}
MAX_OUTPUT_TOKENS = 32768


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        # Never forward the bearer token to a redirected endpoint.
        return None


def visible_output(response):
    """Keep answer text, not private reasoning or response/request identifiers."""
    if not isinstance(response, dict):
        raise ValueError('Unexpected response shape')
    chunks = []
    types = []
    for item in response.get('output', []):
        if not isinstance(item, dict):
            raise ValueError('Unexpected output item')
        kind = item.get('type')
        if kind not in {'reasoning', 'message'}:
            raise ValueError('Unexpected output/tool item; unassisted run invalid')
        types.append(kind)
        if kind == 'message':
            for part in item.get('content', []):
                if part.get('type') == 'output_text':
                    if not isinstance(part.get('text'), str):
                        raise ValueError('Unexpected output text')
                    chunks.append(part['text'])
    return ''.join(chunks), types


def usage_counts(response):
    usage = response.get('usage') or {}
    if not isinstance(usage, dict):
        return None
    result = {k: usage[k] for k in ('input_tokens', 'output_tokens', 'total_tokens')
              if type(usage.get(k)) is int}
    for group, field in [('input_tokens_details', 'cached_tokens'),
                         ('output_tokens_details', 'reasoning_tokens')]:
        detail = usage.get(group)
        if isinstance(detail, dict) and type(detail.get(field)) is int:
            result[group] = {field: detail[field]}
    return result or None


def run(task, config, provider, region, live=False, root=ROOT, opener=None):
    prompt = (root / 'prompts' / (task + '.txt')).read_text()
    destination = root / 'results' / 'amazon-ergo-1.0' / task
    if destination.exists():
        record_path = destination / 'run.json'
        record = json.loads(record_path.read_text()) if record_path.exists() else {}
        print('SKIP existing evidence:', task, record.get('status', 'unfinished'))
        return 0 if record.get('status') == 'completed' else 2
    payload = {'model': config['model'], 'input': prompt,
               'reasoning': {'effort': 'medium'}, 'max_output_tokens': MAX_OUTPUT_TOKENS}
    url = provider['base_url'] + '/responses'
    record = {'model_requested': config['model'], 'task': task,
              'reasoning_effort': 'medium', 'max_output_tokens': MAX_OUTPUT_TOKENS,
              'transport': 'Bedrock Runtime Responses API via Python urllib',
              'client_version': 'Python ' + sys.version.split()[0],
              'source_region': region, 'response_mode': 'single unassisted response',
              'prompt_sha256': hashlib.sha256(prompt.encode()).hexdigest(),
              'status': 'dry_run', 'usage': None, 'automatic_retries': 0,
              'tools_provided': False, 'system_prompt_provided': False}
    if not live:
        print(json.dumps(record))
        return 0
    token = os.environ.get('AWS_BEARER_TOKEN_BEDROCK', '').strip()
    if not token or os.environ.get('AWS_REGION') != region or not os.environ.get('AWS_PROFILE'):
        raise ValueError('Run through with_aws_login.py with the intended named profile and Region')
    destination.mkdir(parents=True, exist_ok=False)
    record['started_at_utc'] = datetime.now(timezone.utc).isoformat()
    record['status'] = 'started'
    (destination / 'run.json').write_text(json.dumps(record, indent=2) + '\n')
    request = urllib.request.Request(url, data=json.dumps(payload).encode(), method='POST',
        headers={'Content-Type': 'application/json', 'Authorization': 'Bearer ' + token})
    start = time.perf_counter()
    code = 3
    try:
        with (opener or urllib.request.build_opener(NoRedirect())).open(request, timeout=300) as reply:
            response = json.load(reply)
        if not isinstance(response, dict):
            raise ValueError('Unexpected response shape')
        record['usage'] = usage_counts(response)
        answer, types = visible_output(response)
        record['output_item_types'] = types
        (destination / 'response.txt').write_text(answer)
        if response.get('status') != 'completed':
            record['status'] = 'incomplete'
            record['error'] = 'Provider did not return completed; preserved without repair or retry'
        else:
            extract_files(answer, destination, TASKS[task])
            record['status'] = 'completed'
            code = 0
    except urllib.error.HTTPError as error:
        # Bodies and headers can contain private project/request identifiers.
        record.update(status='request_failed', http_status=error.code,
                      error='HTTP request rejected; no model-quality score; diagnose before retrying')
        error.close()
    except (urllib.error.URLError, TimeoutError, OSError):
        record.update(status='request_failed', error='Network/IO failure; completion uncertain; no automatic retry')
    except (ValueError, KeyError, TypeError, AttributeError):
        record.update(status='invalid_output', error='Response was not a completed, valid single-file answer')
    record['elapsed_seconds'] = round(time.perf_counter() - start, 3)
    record['exit_code'] = code
    (destination / 'run.json').write_text(json.dumps(record, indent=2) + '\n')
    print(json.dumps(record))
    return code


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--live', action='store_true', help='Make billable requests after a passing smoke test')
    parser.add_argument('--task', choices=TASKS)
    args = parser.parse_args(argv)
    config, provider, region = load_profile()
    for task in [args.task] if args.task else TASKS:
        status = run(task, config, provider, region, live=args.live)
        if status:
            return status
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
