# Tiny HTTP Echo Server
# Usage: python py_http_echo.py [port]
# Then visit http://localhost:8000 and it will echo method, path and headers.
from http.server import BaseHTTPRequestHandler, HTTPServer
import sys, json

class Handler(BaseHTTPRequestHandler):
    def do_GET(self): self._reply()
    def do_POST(self): self._reply()
    def do_PUT(self): self._reply()
    def do_DELETE(self): self._reply()
    def _reply(self):
        length = int(self.headers.get('content-length', 0))
        body = self.rfile.read(length).decode('utf-8', errors='ignore') if length else ''
        data = {
            "method": self.command,
            "path": self.path,
            "headers": {k:v for k,v in self.headers.items()},
            "body": body
        }
        raw = json.dumps(data, indent=2)
        self.send_response(200)
        self.send_header('Content-Type','application/json; charset=utf-8')
        self.end_headers()
        self.wfile.write(raw.encode('utf-8'))

if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv)>1 else 8000
    print(f"Serving on http://localhost:{port}")
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()
