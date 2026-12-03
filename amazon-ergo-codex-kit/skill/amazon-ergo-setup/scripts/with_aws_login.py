"""Run a command with an in-memory Bedrock token from an explicit AWS login profile.

Requires boto3, botocore[crt], and aws-bedrock-token-generator. No token is saved
or printed. This does not log in for you or change project permissions.
"""
import argparse
import os
import subprocess
import sys
from ergo_common import load_profile


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--aws-profile", required=True)
    parser.add_argument("--region", required=True)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args(argv)
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not command:
        parser.error("Supply a command after --.")
    try:
        _, _, region = load_profile()
        if region != args.region:
            raise ValueError("Region mismatch")
    except (OSError, ValueError):
        print("FAIL: Install the Ergo profile and match its endpoint to --region.", file=sys.stderr)
        return 2
    print(f"AWS profile: {args.aws_profile}; source Region: {region}; credential value hidden.", flush=True)
    if args.dry_run:
        print("DRY RUN: No credentials loaded, token generated, or command executed.")
        return 0
    try:
        import boto3
        from aws_bedrock_token_generator import provide_token
        session = boto3.Session(profile_name=args.aws_profile, region_name=region)
        # The generator otherwise creates a separate botocore default session.
        # Pass a provider explicitly so ambient/default profiles cannot win.
        class ProfileCredentials:
            def load(self):
                return session.get_credentials()
        token = provide_token(region=region, aws_credentials_provider=ProfileCredentials())
        if not isinstance(token, str) or not token.strip():
            raise ValueError("Missing token")
    except Exception as error:
        # SDK error bodies may include login URLs. Report only the class here.
        print(f"FAIL: Credential setup ({type(error).__name__}). Check dependencies and refresh the named profile with aws login.", file=sys.stderr)
        return 2
    child_env = os.environ.copy()
    child_env.update(AWS_PROFILE=args.aws_profile, AWS_REGION=region,
                     AWS_DEFAULT_REGION=region, AWS_BEARER_TOKEN_BEDROCK=token)
    try:
        return subprocess.run(command, env=child_env, check=False).returncode
    except OSError:
        print("FAIL: Could not start the requested command. Check its executable path.", file=sys.stderr)
        return 2
    finally:
        child_env.pop("AWS_BEARER_TOKEN_BEDROCK", None)


if __name__ == "__main__":
    sys.exit(main())
