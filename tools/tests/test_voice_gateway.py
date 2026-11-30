"""Offline checks for the voice-gateway connection and credentials."""

import io
import json
import os
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest.mock import patch

from studio_fixture import load_tool

vt = load_tool("voice_gateway_client", "voice/voice_tool.py")


class GatewayTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.env_path = Path(self.temp.name) / ".env"
        self.patches = [patch.dict(os.environ, {}, clear=True),
                        patch.object(vt, "ENV_PATH", self.env_path)]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in reversed(self.patches):
            p.stop()
        self.temp.cleanup()

    def test_config_file_and_environment_precedence(self):
        self.assertEqual(vt.base_url(), "http://127.0.0.1:8800")
        self.env_path.write_text(
            '# local settings\nexport VOICE_GATEWAY_API_KEY="file-key"\n'
            "VOICE_GATEWAY_URL='http://gateway:8800/'\n", encoding="utf-8")
        self.assertEqual(vt.api_key(), "file-key")
        self.assertEqual(vt.base_url(), "http://gateway:8800")
        with patch.dict(os.environ, {"VOICE_GATEWAY_API_KEY": "env-key",
                                     "VOICE_GATEWAY_URL": "http://override:8800/"}):
            self.assertEqual(vt.api_key(), "env-key")
            self.assertEqual(vt.base_url(), "http://override:8800")

    def test_legacy_credentials_are_not_used(self):
        with patch.dict(os.environ, {"ARYICE_API_KEY": "node-key", "ARYICE_URL": "http://old:8787"}):
            self.assertEqual(vt.base_url(), vt.DEFAULT_URL)
            with self.assertRaisesRegex(SystemExit, "VOICE_GATEWAY_API_KEY"):
                vt.api_key()

    def test_authenticated_request_and_audio_response(self):
        response = io.BytesIO(b"AAC")
        response.headers = {"X-Node": "node-a,node-b", "X-Chunks": "2"}
        with patch.dict(os.environ, {"VOICE_GATEWAY_API_KEY": "test-key"}), \
                patch.object(vt.urllib.request, "urlopen", return_value=response) as request:
            audio, headers = vt.tts("Hello.", "orbit")
        req = request.call_args.args[0]
        self.assertEqual(req.full_url, "http://127.0.0.1:8800/tts")
        self.assertEqual(req.get_header("Authorization"), "Bearer test-key")
        self.assertEqual(json.loads(req.data),
                         {"text": "Hello.", "voice": "orbit", "format": "aac", "strict": True, "save": False})
        self.assertEqual(request.call_args.kwargs["timeout"], vt.TTS_TIMEOUT)
        self.assertEqual((audio, headers["X-Chunks"]), (b"AAC", "2"))

    def test_error_redacts_gateway_key(self):
        error = urllib.error.HTTPError("http://localhost", 401, "Unauthorized", {},
                                       io.BytesIO(b'{"error":"UNAUTHORIZED","message":"bad test-key"}'))
        with patch.dict(os.environ, {"VOICE_GATEWAY_API_KEY": "test-key"}), \
                patch.object(vt.urllib.request, "urlopen", side_effect=error):
            with self.assertRaises(vt.AryiceError) as caught:
                vt.call("/status")
        self.assertNotIn("test-key", str(caught.exception))
        self.assertIn("[REDACTED]", str(caught.exception))
        self.assertIn("VOICE_GATEWAY_API_KEY", vt.session_fatal(caught.exception))

    def test_preflight_checks_nodes_and_credentials(self):
        with patch.object(vt, "call", side_effect=[
            (b'{"ok":true,"extension":true,"nodes":{"healthy":2}}', {}),
            (b'{"runtime":"gateway"}', {}),
        ]) as call:
            vt.preflight()
        self.assertEqual(call.call_args_list[0].args, ("/health",))
        self.assertFalse(call.call_args_list[0].kwargs["auth"])
        self.assertEqual(call.call_args_list[1].args, ("/status",))
        with patch.object(vt, "call", return_value=(b'{"ok":true,"extension":false}', {})):
            with self.assertRaisesRegex(SystemExit, "no healthy voice node"):
                vt.preflight()
        with patch.object(vt, "call", side_effect=[
            (b'{"extension":true}', {}),
            vt.AryiceError(401, "UNAUTHORIZED", "bad key"),
        ]):
            with self.assertRaisesRegex(SystemExit, "401"):
                vt.preflight()

    def test_retry_transient_gateway_errors_not_account_limits(self):
        with patch.object(vt, "call", side_effect=[
            vt.AryiceError(503, "NO_NODES_AVAILABLE", "busy"), (b"AAC", {}),
        ]) as call, patch.object(vt.time, "sleep") as sleep:
            self.assertEqual(vt.tts("Hello.", "orbit")[0], b"AAC")
            self.assertEqual(call.call_count, 2)
            sleep.assert_called_once_with(30)
        with patch.object(vt, "call", side_effect=vt.AryiceError(429, "RATE_LIMITED", "wait")) as call:
            with self.assertRaises(vt.AryiceError):
                vt.tts("Hello.", "orbit")
            self.assertEqual(call.call_count, 1)
