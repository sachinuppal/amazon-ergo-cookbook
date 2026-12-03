"""Offline tests of evidence preservation and request safety. No AWS calls."""
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import urllib.error

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import run_ergo as runner


class Reply:
    def __init__(self, payload): self.payload = payload; self.calls = 0
    def open(self, request, timeout):
        self.calls += 1
        self.request = request
        self.timeout = timeout
        return io.StringIO(json.dumps(self.payload))


class RunnerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / 'prompts').mkdir()
        (self.root / 'prompts/01-cart.txt').write_text('Fixed synthetic prompt')
        self.destination = self.root / 'results/amazon-ergo-1.0/01-cart'
        self.config = {'model': 'global.amazon.ergo-1.0'}
        self.provider = {'base_url': 'https://bedrock-runtime.ap-southeast-2.amazonaws.com/openai/v1'}
        self.env = patch.dict(os.environ, {'AWS_PROFILE': 'example', 'AWS_REGION': 'ap-southeast-2',
                                         'AWS_BEARER_TOKEN_BEDROCK': 'fake-private-test-value'})
        self.env.start(); self.addCleanup(self.env.stop)

    def run_case(self, reply, live=True):
        return runner.run('01-cart', self.config, self.provider, 'ap-southeast-2',
                          live=live, root=self.root, opener=reply)

    def response(self, status='completed', path='solution.py'):
        return {'status': status, 'id': 'private-response-id',
                'usage': {'input_tokens': 12, 'output_tokens': 34, 'total_tokens': 46},
                'output': [{'type': 'reasoning', 'summary': 'private reasoning'},
                           {'type': 'message', 'content': [{'type': 'output_text', 'text':
                           json.dumps({'files': [{'path': path, 'content': 'print(1)'}]})}]}]}

    def test_dry_run_never_calls_network_or_creates_output(self):
        reply = Reply(self.response())
        self.assertEqual(self.run_case(reply, live=False), 0)
        self.assertEqual(reply.calls, 0)
        self.assertFalse(self.destination.exists())

    def test_exact_prompt_and_first_response_preserved(self):
        reply = Reply(self.response())
        self.assertEqual(self.run_case(reply), 0)
        body = json.loads(reply.request.data)
        self.assertEqual(body['input'], 'Fixed synthetic prompt')
        self.assertEqual(body['reasoning'], {'effort': 'medium'})
        self.assertNotIn('tools', body)
        self.assertEqual((self.destination / 'solution.py').read_text(), 'print(1)')
        original = (self.destination / 'run.json').read_bytes()
        self.assertEqual(self.run_case(reply), 0)
        self.assertEqual(reply.calls, 1)
        self.assertEqual(original, (self.destination / 'run.json').read_bytes())
        published = ''.join(p.read_text() for p in self.destination.iterdir())
        for value in ('private reasoning', 'private-response-id', 'fake-private-test-value'):
            self.assertNotIn(value, published)

    def test_incomplete_preserved_without_grading_or_retry(self):
        reply = Reply(self.response(status='incomplete'))
        self.assertEqual(self.run_case(reply), 3)
        self.assertEqual(json.loads((self.destination / 'run.json').read_text())['status'], 'incomplete')
        self.assertTrue((self.destination / 'response.txt').exists())
        self.assertFalse((self.destination / 'solution.py').exists())
        self.assertEqual(self.run_case(reply), 2)
        self.assertEqual(reply.calls, 1)

    def test_untrusted_file_path_cannot_escape(self):
        self.assertEqual(self.run_case(Reply(self.response(path='../../../escaped.py'))), 3)
        self.assertFalse(list(self.root.rglob('escaped.py')))
        self.assertTrue((self.destination / 'response.txt').exists())

    def test_region_mismatch_prevents_network(self):
        reply = Reply(self.response())
        with patch.dict(os.environ, {'AWS_REGION': 'us-east-1'}), self.assertRaises(ValueError):
            self.run_case(reply)
        self.assertEqual(reply.calls, 0)
        self.assertFalse(self.destination.exists())

    def test_http_failure_has_no_score_no_private_body_no_retry(self):
        reply = Reply({})
        def fail(*args, **kwargs):
            reply.calls += 1
            raise urllib.error.HTTPError('https://example.test', 400, 'private-error', {},
                                         io.BytesIO(b'private-body'))
        reply.open = fail
        self.assertEqual(self.run_case(reply), 3)
        record = (self.destination / 'run.json').read_text()
        self.assertEqual(json.loads(record)['status'], 'request_failed')
        self.assertNotIn('private-body', record)
        self.assertEqual(reply.calls, 1)

    def test_redirect_rejected(self):
        self.assertIsNone(runner.NoRedirect().redirect_request(None, None, 302, '', {}, 'https://example.test'))


if __name__ == '__main__':
    unittest.main()
