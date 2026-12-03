"""Read-only local checks. Does not send a model request or show credential values."""
import os
import re
import shutil
import subprocess
from ergo_common import load_profile, profile_path


def main():
    failures = 0
    print("Python 3.11+ is running. No network request will be made.")
    executable = shutil.which("codex")
    if not executable:
        print("FAIL: Codex CLI is not on PATH.")
        failures += 1
    else:
        try:
            result = subprocess.run([executable, "--version"], capture_output=True, text=True, timeout=15)
            match = re.search(r"(\d+)\.(\d+)\.(\d+)", result.stdout)
            version = tuple(map(int, match.groups())) if match else (0, 0, 0)
            if result.returncode or version < (0, 134, 0):
                print("FAIL: Update Codex to 0.134.0 or later for this profile format.")
                failures += 1
            else:
                print("PASS: Codex version " + ".".join(map(str, version)))
        except (OSError, subprocess.SubprocessError):
            print("FAIL: Could not check Codex version.")
            failures += 1
    if shutil.which("git"):
        print("PASS: Git is available for the demo workspace.")
    else:
        print("FAIL: Git is not on PATH; install it for the demo.")
        failures += 1
    try:
        config, provider, region = load_profile()
        print(f"PASS: Valid profile at {profile_path()}")
        print(f"Target: {config['model']} | {region} | Responses API")
        if os.environ.get("AWS_REGION") != region:
            print("FAIL: Set AWS_REGION to the source region in the profile URL.")
            failures += 1
    except (OSError, ValueError):
        print("FAIL: Profile missing or invalid. Install or inspect ergo.config.toml.")
        failures += 1
    if os.environ.get("AWS_BEARER_TOKEN_BEDROCK", "").strip():
        print("PASS: Credential variable is present (value hidden; validity untested).")
    else:
        print("FAIL: Set the Bedrock credential privately in this shell.")
        failures += 1
    print("Cloud access and effective Codex routing still require the live checks.")
    return 2 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
