"""One bounded Responses request. Dry-run unless --live is explicitly supplied."""
import argparse
import json
import os
import urllib.error
import urllib.request
from ergo_common import load_profile


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Make one billable request to AWS.")
    args = parser.parse_args(argv)
    try:
        config, provider, region = load_profile()
    except (OSError, ValueError):
        print("FAIL: Install and validate ergo.config.toml first.")
        return 2
    url = provider["base_url"] + "/responses"
    print(f"Target: {config['model']} at {url}")
    print("One request; max_output_tokens=8192; no automatic retries.")
    if not args.live:
        print("DRY RUN: No network call. Add --live to run a billable AWS check.")
        return 0
    token = os.environ.get("AWS_BEARER_TOKEN_BEDROCK", "").strip()
    if not token or os.environ.get("AWS_REGION") != region:
        print("FAIL: Set the credential privately and match AWS_REGION to the profile.")
        return 2
    payload = {
        "model": config["model"],
        "input": "Reply with exactly ERGO_OK and no other text.",
        "reasoning": {"effort": config["model_reasoning_effort"]},
        "max_output_tokens": 8192,
    }
    request = urllib.request.Request(
        url, data=json.dumps(payload).encode("utf-8"), method="POST",
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {token}"},
    )
    # Do not forward a bearer credential to a redirected endpoint.
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            return None
    try:
        opener = urllib.request.build_opener(NoRedirect())
        with opener.open(request, timeout=60) as response:
            result = json.load(response)
    except urllib.error.HTTPError as error:
        print(f"FAIL: HTTP {error.code}. See the troubleshooting table; no retry was made.")
        return 3
    except (urllib.error.URLError, TimeoutError, OSError, ValueError):
        print("FAIL: Network or response parsing error. Check AWS before retrying; a request may have completed.")
        return 3
    if not isinstance(result, dict):
        print("FAIL: Unexpected response shape.")
        return 3
    chunks = []
    for item in result.get("output", []):
        if isinstance(item, dict) and item.get("type") == "message":
            for part in item.get("content", []):
                if isinstance(part, dict) and part.get("type") == "output_text":
                    chunks.append(str(part.get("text", "")))
    matched = "".join(chunks).strip() == "ERGO_OK"
    completed = result.get("status") == "completed"
    usage = result.get("usage") or {}
    if isinstance(usage, dict):
        counts = {k: v for k, v in usage.items() if k in {"input_tokens", "output_tokens", "total_tokens"} and isinstance(v, int)}
        print("Reported token usage:", json.dumps(counts, sort_keys=True))
    if not completed or not matched:
        print("FAIL: Response was incomplete or did not match ERGO_OK. No retry was made.")
        return 3
    print("PASS: Completed response matched ERGO_OK. Next verify Codex /status and local tool use.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
