# Install the Amazon Ergo setup skill

Use a working Codex session and an installation that supports skills. The package is at `amazon-ergo-codex-kit/skill/amazon-ergo-setup`. Keep the entire folder together.

For macOS or Linux, from the repository root:

```sh
python3 - <<'PY'
from pathlib import Path
import os, shutil
source = Path('amazon-ergo-codex-kit/skill/amazon-ergo-setup')
codex_dir = Path(os.environ.get('CODEX_HOME', str(Path.home() / '.codex')))
target = codex_dir / 'skills' / source.name
if target.exists():
    raise SystemExit(f'Already exists: {target}. Review it before replacing it.')
target.parent.mkdir(parents=True, exist_ok=True)
shutil.copytree(source, target)
print(f'Installed {target}')
PY
```

This copies local files only; it makes no AWS request. Windows users can run the equivalent Python block in a Python 3.11+ session or copy the complete folder manually. The Windows path has been documented but not executed in our validation.

Restart Codex or refresh skill discovery as required by your client, then invoke `$amazon-ergo-setup`. Use the official client documentation if your version has a different supported skill location. Read [SKILL.md](../amazon-ergo-codex-kit/skill/amazon-ergo-setup/SKILL.md) for the workflow and [the guidebook](../amazon-ergo-codex-kit/guidebook.md) for prerequisites, authentication and commands.

Supply your chosen AWS profile, selected Region and experience. The example `amazon-ergo` profile belongs to your own environment; no credentials are included. Reuse an existing choice instead of silently switching projects.

To update, compare the existing skill with the new release, back up your modifications, then replace the folder intentionally. Removing the copied skill folder removes the skill; it does not revoke AWS credentials or remove a separately installed Codex provider profile.
