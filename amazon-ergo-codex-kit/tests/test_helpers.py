import contextlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import types
import unittest
from unittest.mock import patch
import urllib.error

SCRIPTS = Path(__file__).resolve().parents[1] / "skill/amazon-ergo-setup/scripts"
sys.path.insert(0, str(SCRIPTS))
import ergo_common
import install_profile
import preflight
import smoke_test
import with_aws_login


class HelperTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.profile = self.root / "ergo.config.toml"
        self.template = (ergo_common.SKILL_ROOT / "assets/ergo.config.toml").read_text()
        self.profile.write_text(self.template)
        self.environment = patch.dict(os.environ, {
            "CODEX_HOME": str(self.root),
            "AWS_REGION": "ap-southeast-2",
            "AWS_BEARER_TOKEN_BEDROCK": "TEST_ONLY_NOT_A_REAL_CREDENTIAL",
        })
        self.environment.start()

    def tearDown(self):
        self.environment.stop()
        self.temp.cleanup()

    def capture(self, function, *args):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(buffer):
            result = function(*args)
        self.assertNotIn("TEST_ONLY_NOT_A_REAL_CREDENTIAL", buffer.getvalue())
        return result, buffer.getvalue()

    def test_install_preserves_default_and_refuses_conflict(self):
        original = b'model = "keep-existing-model"\n'
        (self.root / "config.toml").write_bytes(original)
        self.profile.unlink()
        result, _ = self.capture(install_profile.install)
        self.assertEqual(result, 0)
        self.assertEqual((self.root / "config.toml").read_bytes(), original)
        self.assertEqual(self.capture(install_profile.install)[0], 0)
        self.profile.write_text("# existing different profile")
        self.assertEqual(self.capture(install_profile.install)[0], 2)
        self.assertEqual(self.profile.read_text(), "# existing different profile")

    def test_rejects_wrong_host_before_network(self):
        self.profile.write_text(self.template.replace("bedrock-runtime.ap-southeast-2.amazonaws.com", "example.com"))
        with patch("urllib.request.build_opener") as build:
            self.assertEqual(self.capture(smoke_test.main, ["--live"])[0], 2)
            build.assert_not_called()

    def test_dry_run_never_builds_network_client(self):
        with patch("urllib.request.build_opener") as build:
            code, output = self.capture(smoke_test.main, [])
            self.assertEqual(code, 0)
            self.assertIn("DRY RUN", output)
            build.assert_not_called()

    def test_install_uses_requested_region_without_changing_existing_profile(self):
        self.profile.unlink()
        self.assertEqual(self.capture(install_profile.install, self.profile, "eu-west-1")[0], 0)
        self.assertEqual(ergo_common.load_profile(self.profile)[2], "eu-west-1")
        self.assertEqual(self.capture(install_profile.install, self.profile, "ap-southeast-2")[0], 2)
        self.assertEqual(ergo_common.load_profile(self.profile)[2], "eu-west-1")

    def test_login_wrapper_dry_run_and_mismatch_never_execute(self):
        with patch("subprocess.run") as run:
            self.assertEqual(self.capture(with_aws_login.main, ["--aws-profile", "example", "--region", "ap-southeast-2", "--dry-run", "--", "codex"])[0], 0)
            self.assertEqual(self.capture(with_aws_login.main, ["--aws-profile", "example", "--region", "eu-west-1", "--", "codex"])[0], 2)
            run.assert_not_called()

    def test_login_wrapper_uses_named_profile_and_only_child_environment(self):
        from unittest.mock import Mock
        sdk = types.SimpleNamespace(Session=Mock())
        generator = types.SimpleNamespace(provide_token=Mock(return_value="TEST_ONLY_NOT_A_REAL_CREDENTIAL"))
        seen = {}
        def child(command, env, check):
            seen.update(command=command, env=env.copy())
            return subprocess.CompletedProcess(command, 7)
        with patch.dict(sys.modules, {"boto3": sdk, "aws_bedrock_token_generator": generator}), patch("subprocess.run", side_effect=child):
            before = os.environ.copy()
            code, _ = self.capture(with_aws_login.main, ["--aws-profile", "chosen-project", "--region", "ap-southeast-2", "--", "codex", "--profile", "ergo"])
            self.assertEqual(code, 7)
            sdk.Session.assert_called_once_with(profile_name="chosen-project", region_name="ap-southeast-2")
            generator.provide_token.assert_called_once()
            token_args = generator.provide_token.call_args.kwargs
            self.assertEqual(token_args["region"], "ap-southeast-2")
            self.assertIs(token_args["aws_credentials_provider"].load(), sdk.Session.return_value.get_credentials.return_value)
            self.assertEqual(seen["env"]["AWS_PROFILE"], "chosen-project")
            self.assertEqual(seen["env"]["AWS_BEARER_TOKEN_BEDROCK"], "TEST_ONLY_NOT_A_REAL_CREDENTIAL")
            self.assertEqual(seen["command"], ["codex", "--profile", "ergo"])
            self.assertEqual(dict(os.environ), before)

    def test_missing_key_and_wrong_region_do_not_call_network(self):
        for variable, value in (("AWS_BEARER_TOKEN_BEDROCK", ""), ("AWS_REGION", "eu-west-1")):
            with patch.dict(os.environ, {variable: value}), patch("urllib.request.build_opener") as build:
                self.assertEqual(self.capture(smoke_test.main, ["--live"])[0], 2)
                build.assert_not_called()

    def test_live_request_is_bounded_and_success_is_parsed(self):
        body = {"status": "completed", "output": [{"type": "message", "content": [{"type": "output_text", "text": "ERGO_OK"}]}], "usage": {"input_tokens": 20, "output_tokens": 12}}
        with patch("urllib.request.build_opener") as build:
            build.return_value.open.return_value = io.BytesIO(json.dumps(body).encode())
            code, output = self.capture(smoke_test.main, ["--live"])
            self.assertEqual(code, 0)
            self.assertIn("PASS", output)
            build.return_value.open.assert_called_once()
            request = build.return_value.open.call_args.args[0]
            data = json.loads(request.data)
            self.assertEqual(data["max_output_tokens"], 8192)
            self.assertEqual(data["model"], "global.amazon.ergo-1.0")
            self.assertEqual(build.return_value.open.call_args.kwargs["timeout"], 60)
            redirect = build.call_args.args[0]
            self.assertIsNone(redirect.redirect_request(None, None, 302, "", {}, "https://example.com"))

    def test_incomplete_response_does_not_pass(self):
        body = {"status": "incomplete", "output": []}
        with patch("urllib.request.build_opener") as build:
            build.return_value.open.return_value = io.BytesIO(json.dumps(body).encode())
            self.assertEqual(self.capture(smoke_test.main, ["--live"])[0], 3)
            build.return_value.open.assert_called_once()

    def test_http_error_and_timeout_have_no_retry_or_secret_log(self):
        errors = [urllib.error.HTTPError("https://example.com", 403, "Forbidden", {}, None), TimeoutError()]
        for error in errors:
            with patch("urllib.request.build_opener") as build:
                build.return_value.open.side_effect = error
                self.assertEqual(self.capture(smoke_test.main, ["--live"])[0], 3)
                build.return_value.open.assert_called_once()

    def test_preflight_checks_version_and_hides_secret(self):
        with patch("shutil.which", return_value="/test/tool"), patch("subprocess.run") as run:
            run.return_value = subprocess.CompletedProcess([], 0, "codex-cli 0.144.6", "")
            code, output = self.capture(preflight.main)
            self.assertEqual(code, 0)
            self.assertIn("value hidden", output)
            run.return_value = subprocess.CompletedProcess([], 0, "codex-cli 0.100.0", "")
            self.assertEqual(self.capture(preflight.main)[0], 2)


if __name__ == "__main__":
    unittest.main()
