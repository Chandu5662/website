#!/usr/bin/env python3
"""Minimal HTTP app for a DevOps end-to-end smoke test."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os


class AppHandler(BaseHTTPRequestHandler):
    def _send_json(self, status_code: int, payload: dict) -> None:
        response = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)

    def do_GET(self) -> None:  # noqa: N802
        if self.path == "/health":
            self._send_json(200, {"status": "ok"})
            return

        if self.path == "/":
            self._send_json(200, {"app": "devops-e2e-one-test", "message": "ready"})
            return

        self._send_json(404, {"error": "not found"})


def run() -> None:
    port = int(os.getenv("PORT", "8080"))
    server = HTTPServer(("0.0.0.0", port), AppHandler)
    print(f"devops-e2e-one-test app listening on :{port}")
    server.serve_forever()


if __name__ == "__main__":
    run()
