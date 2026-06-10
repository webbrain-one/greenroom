#!/usr/bin/env python3
"""greenroom 本地服务：控制台 + 工作台直连，免去「打开文件夹」步骤。

    python3 serve.py ~/my-interview-workspace        # 指定工作台目录
    python3 serve.py                                  # 不指定 = 内置示例模式（控制台里点「看示例」）

零依赖，标准库。启动后自动开浏览器：
    /app               控制台（app/greenroom.html）
    /workspace/bundle  工作台所有 .md 全文 + 资产清单（JSON，实时读盘）
    /workspace/file    单文件取回（?path=，支持 pdf 等二进制）

实时助手的提词后端是另一个服务（协议见 docs/realtime-bridge.md），与本服务可分可合。
"""
import json
import sys
import webbrowser
from pathlib import Path
from urllib.parse import urlparse, parse_qs, unquote
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = 8787
ROOT = Path(__file__).resolve().parent
APP = ROOT / "app" / "greenroom.html"
WORKSPACE = Path(sys.argv[1]).expanduser().resolve() if len(sys.argv) > 1 else None


def workspace_bundle():
    files, assets = {}, []
    if WORKSPACE and WORKSPACE.exists():
        for fp in sorted(WORKSPACE.rglob("*")):
            try:
                rel = fp.relative_to(WORKSPACE).as_posix()
                if any(seg.startswith(".") for seg in rel.split("/")):
                    continue
                if rel.count("/") > 4 or fp.is_dir():
                    continue
                suffix = fp.suffix.lower()
                if suffix in (".md", ".markdown"):
                    files[rel] = fp.read_text(encoding="utf-8")
                elif suffix == ".pdf":
                    assets.append(rel)
            except Exception:
                continue
    return {"root": WORKSPACE.name if WORKSPACE else "", "files": files, "assets": assets}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def _send(self, code, body=b"", ctype="text/plain; charset=utf-8"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        if body:
            self.wfile.write(body)

    def do_GET(self):
        url = urlparse(self.path)
        route = url.path
        if route == "/":
            self.send_response(302)
            self.send_header("Location", "/app")
            self.end_headers()
        elif route == "/app":
            self._send(200, APP.read_bytes(), "text/html; charset=utf-8")
        elif route == "/workspace/bundle":
            if WORKSPACE is None:
                self._send(404, b"no workspace mounted")
                return
            self._send(200, json.dumps(workspace_bundle(), ensure_ascii=False).encode("utf-8"),
                       "application/json; charset=utf-8")
        elif route == "/workspace/file":
            rel = unquote((parse_qs(url.query).get("path") or [""])[0])
            if WORKSPACE is None or not rel or rel.startswith("/") or ".." in rel.split("/"):
                self._send(400, b"bad path")
                return
            fp = WORKSPACE / rel
            if not (fp.exists() and fp.is_file()):
                self._send(404, b"not found")
                return
            suffix = fp.suffix.lower()
            ctype = ("application/pdf" if suffix == ".pdf"
                     else "text/markdown; charset=utf-8" if suffix in (".md", ".markdown")
                     else "application/octet-stream")
            self._send(200, fp.read_bytes(), ctype)
        else:
            self._send(404, b"not found")


def main():
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    ws = str(WORKSPACE) if WORKSPACE else "（未挂载，控制台内点「看示例」或拖文件夹）"
    print("greenroom 已启动")
    print(f"  控制台   http://127.0.0.1:{PORT}/app")
    print(f"  工作台   {ws}")
    print("  关闭     Control + C")
    webbrowser.open(f"http://127.0.0.1:{PORT}/app")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n已关闭。")


if __name__ == "__main__":
    main()
