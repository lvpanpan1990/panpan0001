#!/usr/bin/env python3
"""A tiny web-based Hello World built with Python's standard library."""

from __future__ import annotations

import argparse
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PAGE = """<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Hello World · Python</title>
  <style>
    * { box-sizing: border-box; }
    body {
      margin: 0;
      min-height: 100vh;
      display: grid;
      place-items: center;
      font-family: "Segoe UI", "Microsoft YaHei", system-ui, sans-serif;
      color: #f8fafc;
      background: radial-gradient(circle at 20% 20%, #1e3a8a, #020617 65%);
    }
    main {
      width: min(90vw, 560px);
      padding: 48px 40px;
      text-align: center;
      border: 1px solid rgba(255, 255, 255, .15);
      border-radius: 24px;
      background: rgba(15, 23, 42, .65);
      box-shadow: 0 24px 80px rgba(0, 0, 0, .45);
      backdrop-filter: blur(10px);
    }
    .badge {
      display: inline-block;
      padding: 6px 14px;
      border-radius: 999px;
      font-size: 13px;
      letter-spacing: .08em;
      color: #93c5fd;
      background: rgba(59, 130, 246, .16);
      border: 1px solid rgba(147, 197, 253, .3);
    }
    h1 {
      margin: 22px 0 10px;
      font-size: clamp(2.4rem, 8vw, 4rem);
      line-height: 1.05;
      background: linear-gradient(90deg, #60a5fa, #a78bfa, #f472b6);
      -webkit-background-clip: text;
      background-clip: text;
      color: transparent;
    }
    p {
      margin: 12px 0;
      color: #cbd5e1;
      line-height: 1.7;
    }
    code {
      display: inline-block;
      margin-top: 18px;
      padding: 10px 16px;
      border-radius: 10px;
      color: #bbf7d0;
      background: #020617;
      border: 1px solid rgba(255, 255, 255, .1);
      font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    }
  </style>
</head>
<body>
  <main>
    <span class="badge">POWERED BY PYTHON</span>
    <h1>Hello, World!</h1>
    <p>你好，世界！这是一个用 Python 标准库提供的网页。</p>
    <p>不需要安装任何第三方依赖。</p>
    <code>python app.py</code>
  </main>
</body>
</html>
""".encode("utf-8")


class HelloHandler(BaseHTTPRequestHandler):
    """Serve the Hello World page and a small 404 response."""

    def do_GET(self) -> None:
        path = self.path.split("?", 1)[0]

        if path in {"/", "/index.html"}:
            self._send(200, "text/html; charset=utf-8", PAGE)
        elif path == "/favicon.ico":
            self._send(204, "image/x-icon", b"")
        else:
            self._send(404, "text/plain; charset=utf-8", b"404 - Not Found\n")

    def _send(self, status: int, content_type: str, body: bytes) -> None:
        self.send_response(status)
        if status != 204:
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if body:
            self.wfile.write(body)


def main() -> None:
    env_port = os.environ.get("PORT")
    parser = argparse.ArgumentParser(
        description="Serve a Hello World page using Python's standard library."
    )
    parser.add_argument(
        "--host",
        default=os.environ.get(
            "HOST", "0.0.0.0" if env_port else "127.0.0.1"
        ),
        help="Address to bind (default: 127.0.0.1, or 0.0.0.0 when PORT is set)",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=int(env_port or "8000"),
        help="Port to listen on (default: 8000, or the PORT environment variable)",
    )
    args = parser.parse_args()

    display_host = "127.0.0.1" if args.host == "0.0.0.0" else args.host
    with ThreadingHTTPServer((args.host, args.port), HelloHandler) as server:
        print(f"Hello World is running at http://{display_host}:{args.port}")
        print("Press Ctrl+C to stop.")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")


if __name__ == "__main__":
    main()
