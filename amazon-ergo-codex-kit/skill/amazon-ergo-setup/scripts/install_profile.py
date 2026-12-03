"""Install only a new Ergo profile; never replace differing existing content."""
import argparse
import re
import sys
from ergo_common import SKILL_ROOT, load_profile, profile_path


def install(destination=None, region="ap-southeast-2"):
    if not re.fullmatch(r"[a-z]{2}-[a-z]+-\d+", region):
        raise ValueError("Use a commercial AWS Region identifier.")
    destination = destination or profile_path()
    template = SKILL_ROOT / "assets" / "ergo.config.toml"
    load_profile(template)
    content = template.read_text().replace("bedrock-runtime.ap-southeast-2.amazonaws.com", f"bedrock-runtime.{region}.amazonaws.com").encode()
    destination.parent.mkdir(parents=True, exist_ok=True)
    try:
        with destination.open("xb") as handle:
            handle.write(content)
    except FileExistsError:
        if destination.is_file() and destination.read_bytes() == content:
            print(f"Already installed: {destination}")
            return 0
        print(f"Not overwritten: {destination}. Compare and back up before editing.", file=sys.stderr)
        return 2
    print(f"Created: {destination}")
    print("No credentials or default config were changed. Launch: codex --profile ergo")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--region", default="ap-southeast-2", help="Your confirmed selected Region; verify Ergo support first.")
    args = parser.parse_args()
    try:
        sys.exit(install(region=args.region))
    except (OSError, ValueError):
        print("Could not install the profile. Check the target path and template.", file=sys.stderr)
        sys.exit(2)
