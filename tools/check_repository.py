"""Check public links, source syntax, keyword integrity and evidence hashes offline."""
import ast
import hashlib
import json
from pathlib import Path
import re
import tomllib
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
SKIP = {'.git', 'node_modules', '__pycache__', '.venv', 'output', 'dist', 'tmp'}
errors = []
files = [p for p in ROOT.rglob('*') if p.is_file() and not any(x in SKIP for x in p.relative_to(ROOT).parts)]

for path in files:
    relative = str(path.relative_to(ROOT))
    if path.suffix == '.py':
        try:
            ast.parse(path.read_text())
        except SyntaxError as error:
            errors.append(f'{relative}: {error}')
    if path.suffix in {'.json', '.toml'}:
        try:
            (json.loads if path.suffix == '.json' else tomllib.loads)(path.read_text())
        except ValueError as error:
            errors.append(f'{relative}: {error}')
    if path.suffix == '.md':
        # Links inside code fences are illustrative, not navigation targets.
        text = re.sub(r'```.*?```', '', path.read_text(), flags=re.S)
        for href in re.findall(r'\]\(([^)]+)\)', text):
            if re.match(r'^[a-zA-Z][\w+.-]*:', href) or href.startswith('#'):
                continue
            target = unquote(href.split('#')[0].split('?')[0]).strip('<>')
            if target and not (path.parent / target).exists():
                errors.append(f'{relative}: missing link {href}')
    if path.suffix in {'.md', '.py', '.json', '.txt', '.toml', '.yml', '.yaml', '.cjs', '.html'}:
        text = path.read_text()
        # Only unmistakable credential formats; fixtures and env names are allowed.
        secret = re.search(r'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b|\bgh[pousr]_[A-Za-z0-9]{30,}\b|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----', text)
        if secret:
            errors.append(f'{relative}: possible credential; inspect privately')

rows = json.loads((ROOT/'research/keywords-100.json').read_text())
if len(rows) != 100 or len({r['keyword'] for r in rows}) != 100:
    errors.append('Keyword map must contain exactly 100 unique phrases')
if [r['id'] for r in rows] != list(range(1, 101)):
    errors.append('Keyword IDs are not 1 through 100')
if sum(r['demand_evidence'] == 'observed_signal' for r in rows) != 22:
    errors.append('Update the research summary when observed keyword evidence changes')
table = (ROOT/'research/KEYWORDS-100.md').read_text()
if len(re.findall(r'^\| \d+ \|', table, re.M)) != 100:
    errors.append('Readable keyword table must contain exactly 100 numbered rows')

bench = ROOT/'benchmarks/2026-12-03'
manifest = bench/'manifest.json'
if not manifest.exists():
    errors.append('Missing public benchmark manifest')
else:
    for name, expected in json.loads(manifest.read_text())['files'].items():
        path = bench/name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            errors.append(f'Benchmark evidence hash mismatch: {name}')

if errors:
    raise SystemExit('\n'.join(errors))
print(f'PASS: {len(files)} public files; local links, syntax, keyword map and benchmark hashes checked.')
