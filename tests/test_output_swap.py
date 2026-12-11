from __future__ import annotations

import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import call, patch

from naru.config import BuildConfig, load_config
from naru.engine import config as engine_config
from naru.engine.build import _rename_output, build


def windows_error(code):
    error = PermissionError("locked by Windows")
    error.winerror = code
    return error


class OutputRenameTests(unittest.TestCase):
    def test_transient_windows_errors_recover_with_bounded_wait(self):
        for code in (5, 32, 33):
            with (
                self.subTest(code=code),
                patch("naru.engine.build.sys.platform", "win32"),
                patch.object(
                    Path, "rename", side_effect=[windows_error(code), None]
                ) as rename,
                patch("naru.engine.build.time.sleep") as sleep,
            ):
                _rename_output(Path("stage"), Path("output"))
                self.assertEqual(rename.call_count, 2)
                sleep.assert_called_once_with(0.01)

    def test_persistent_denial_is_not_swallowed(self):
        error = windows_error(5)
        with (
            patch("naru.engine.build.sys.platform", "win32"),
            patch.object(Path, "rename", side_effect=error) as rename,
            patch("naru.engine.build.time.sleep") as sleep,
            self.assertRaises(PermissionError) as caught,
        ):
            _rename_output(Path("stage"), Path("output"))
        self.assertIs(caught.exception, error)
        self.assertEqual(rename.call_count, 4)
        self.assertEqual(sleep.call_args_list, [call(0.01), call(0.05), call(0.1)])

    def test_other_errors_and_platforms_are_not_retried(self):
        for platform, error in (
            ("linux", windows_error(5)),
            ("win32", FileNotFoundError("missing")),
            ("win32", windows_error(183)),
            ("win32", PermissionError("no Windows error code")),
        ):
            with (
                self.subTest(platform=platform, error=error),
                patch("naru.engine.build.sys.platform", platform),
                patch.object(Path, "rename", side_effect=error) as rename,
                patch("naru.engine.build.time.sleep") as sleep,
                self.assertRaises(OSError) as caught,
            ):
                _rename_output(Path("stage"), Path("output"))
            self.assertIs(caught.exception, error)
            rename.assert_called_once()
            sleep.assert_not_called()


class OutputRollbackTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        config = self.root / "naru.yml"
        config.write_text(
            "site_name: Test\nsite_origin: https://example.com\n", encoding="utf-8"
        )
        self.output = self.root / "published"
        self.output.mkdir()
        (self.output / "index.html").write_bytes(b"previous output")
        self.config = BuildConfig(self.root, self.output, load_config(config))

    def stage(self, config):
        (engine_config.OUT_DIR / "index.html").write_bytes(b"new output")
        return "[DONE]"

    def test_exhausted_publish_restores_previous_bytes(self):
        real_rename = Path.rename
        publish_calls = []

        def rename(path, target):
            if path.name == "output":
                publish_calls.append(path)
                raise windows_error(5)
            return real_rename(path, target)

        stdout = io.StringIO()
        with (
            patch("naru.engine.build.sys.platform", "win32"),
            patch("naru.engine.build._build", self.stage),
            patch("naru.engine.build.time.sleep"),
            patch.object(Path, "rename", rename),
            redirect_stdout(stdout),
            self.assertRaises(PermissionError),
        ):
            build(self.config)
        self.assertEqual(len(publish_calls), 4)
        self.assertEqual((self.output / "index.html").read_bytes(), b"previous output")
        self.assertNotIn("[DONE]", stdout.getvalue())
        self.assertEqual(list(self.root.glob(".naru-build-*")), [])

    def test_failed_rollback_keeps_backup_and_reports_location(self):
        real_rename = Path.rename

        def rename(path, target):
            if path.name in ("output", "previous"):
                raise windows_error(5)
            return real_rename(path, target)

        with (
            patch("naru.engine.build.sys.platform", "win32"),
            patch("naru.engine.build._build", self.stage),
            patch("naru.engine.build.time.sleep"),
            patch.object(Path, "rename", rename),
            self.assertRaisesRegex(OSError, "previous output is at") as caught,
        ):
            build(self.config)
        workspaces = list(self.root.glob(".naru-build-*"))
        self.assertEqual(len(workspaces), 1)
        backup = workspaces[0] / "previous"
        self.assertEqual((backup / "index.html").read_bytes(), b"previous output")
        self.assertIn(str(backup), str(caught.exception))

    def test_backup_failure_preserves_original_output(self):
        with (
            patch("naru.engine.build.sys.platform", "win32"),
            patch("naru.engine.build._build", self.stage),
            patch("naru.engine.build.time.sleep"),
            patch.object(Path, "rename", side_effect=windows_error(5)),
            self.assertRaises(PermissionError),
        ):
            build(self.config)
        self.assertEqual((self.output / "index.html").read_bytes(), b"previous output")
        self.assertEqual(list(self.root.glob(".naru-build-*")), [])
