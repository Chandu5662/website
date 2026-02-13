#!/usr/bin/env python3
"""End-to-end smoke test for the sample app."""

import json
import os
import socket
import subprocess
import time
import unittest
from urllib.request import urlopen


def _free_port() -> int:
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    sock.close()
    return port


class DevOpsE2ETest(unittest.TestCase):
    def test_root_and_health_endpoints(self) -> None:
        port = _free_port()
        env = os.environ.copy()
        env["PORT"] = str(port)

        proc = subprocess.Popen(
            ["python3", "app.py"],
            cwd=os.path.dirname(__file__),
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        try:
            deadline = time.time() + 5
            while time.time() < deadline:
                try:
                    with urlopen(f"http://127.0.0.1:{port}/health", timeout=0.5) as resp:
                        if resp.status == 200:
                            break
                except Exception:
                    time.sleep(0.1)
            else:
                self.fail("App did not become ready in time")

            with urlopen(f"http://127.0.0.1:{port}/", timeout=1) as resp:
                self.assertEqual(resp.status, 200)
                payload = json.loads(resp.read().decode("utf-8"))
                self.assertEqual(payload["app"], "devops-e2e-one-test")
                self.assertEqual(payload["message"], "ready")

            with urlopen(f"http://127.0.0.1:{port}/health", timeout=1) as resp:
                self.assertEqual(resp.status, 200)
                payload = json.loads(resp.read().decode("utf-8"))
                self.assertEqual(payload["status"], "ok")
        finally:
            proc.terminate()
            proc.wait(timeout=3)


if __name__ == "__main__":
    unittest.main()
