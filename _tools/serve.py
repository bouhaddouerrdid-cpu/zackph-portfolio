"""Local preview with the same addresses as online (/film, not /film.html).
Run from the repository root: python -I _tools/serve.py [port]"""
import os
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = str(Path(__file__).resolve().parent.parent)


class Pages(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        full = super().translate_path(path)
        return full + ".html" if not os.path.exists(full) and os.path.exists(full + ".html") else full

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


port = int(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("PORT", 8765))
ThreadingHTTPServer(("127.0.0.1", port), partial(Pages, directory=ROOT)).serve_forever()
