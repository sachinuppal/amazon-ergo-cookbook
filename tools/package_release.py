"""Package the reviewed public kit, evidence and docs; no AWS calls or uploads."""
import hashlib
from pathlib import Path
import shutil
import zipfile

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT/'amazon-ergo-codex-kit'
OUT = ROOT/'dist'
OUT.mkdir(exist_ok=True)
for stem in ['guidebook', 'video-execution-plan']:
    source = ROOT/'output/pdf'/f'{stem}.pdf'
    if not source.is_file():
        raise SystemExit(f'Build and visually review {source.name} before packaging.')
    shutil.copy2(source, KIT/source.name)
    shutil.copy2(source, OUT/source.name)

excluded = {'node_modules', '__pycache__', '.venv', '.git', 'tmp', 'output', 'dist'}
allowed_roots = {'amazon-ergo-codex-kit', 'benchmarks', 'research', 'docs', 'tools'}
allowed_files = {'README.md', 'SETUP-STATUS.md', 'REUSE.txt', 'ROADMAP.md', 'CHANGELOG.md', 'CONTRIBUTING.md'}
files = []
for path in sorted(ROOT.rglob('*')):
    rel = path.relative_to(ROOT)
    if not path.is_file() or any(part in excluded for part in rel.parts):
        continue
    if rel.parts[0] not in allowed_roots and str(rel) not in allowed_files:
        continue
    if path.name in {'events.jsonl', 'SHA256SUMS.txt'} or path.suffix in {'.log', '.pyc'}:
        continue
    files.append(path)

archive = OUT/'amazon-ergo-video-giveaway.zip'
with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as bundle:
    for path in files:
        bundle.write(path, 'amazon-ergo-cookbook/'+path.relative_to(ROOT).as_posix())
    sums = ''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(ROOT).as_posix()}\n' for p in files)
    bundle.writestr('amazon-ergo-cookbook/SHA256SUMS.txt', sums)
artifacts = [OUT/'guidebook.pdf', OUT/'video-execution-plan.pdf', archive]
(OUT/'SHA256SUMS.txt').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in artifacts))
print(f'Packaged {len(files)} public files: {archive}')
