import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import analyze, demo_input
from .web import PAGE

def health_json():
    return '{"ok":true,"agente":"ara1734","porta":17340}'

def handle(method, path, body=""):
    if method == "GET" and path == "/":
        return 200, "text/html; charset=utf-8", PAGE
    if method == "GET" and path == "/api/health":
        return 200, "application/json", health_json()
    if method == "GET" and path == "/api/demo":
        return 200, "application/json", json.dumps(analyze(demo_input()))
    if method == "POST" and path == "/api/call":
        try:
            inp = {**demo_input(), **json.loads(body or "{}")}
        except (ValueError, TypeError):
            return 400, "application/json", '{"error":"invalid JSON"}'
        return 200, "application/json", json.dumps(analyze(inp))
    return 404, "application/json", '{"error":"not found"}'

class Handler(BaseHTTPRequestHandler):
    def _reply(self, method):
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length).decode("utf-8", "replace") if length else ""
        code, ctype, payload = handle(method, self.path.split("?")[0], body)
        data = payload.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self): self._reply("GET")
    def do_POST(self): self._reply("POST")
    def log_message(self, *a): pass

def serve():
    print("ARA 1734 American Football Play Caller at http://127.0.0.1:17340")
    HTTPServer(("127.0.0.1", 17340), Handler).serve_forever()
