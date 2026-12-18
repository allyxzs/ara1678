"""CLI + local HTTP server for ara1678 (127.0.0.1 only)."""
import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import PORT, analyze, demo, grafico
from .web import PAGINA

class Handler(BaseHTTPRequestHandler):
    def _json(self, obj):
        body = json.dumps(obj).encode()
        self.send_response(200); self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if self.path == "/api/health":
            self._json({"ok": True, "agente": "ara1678", "porta": PORT})
        elif self.path == "/api/demo":
            self._json(demo())
        else:
            body = PAGINA.encode()
            self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_POST(self):
        if self.path != "/api/analyze":
            self.send_error(404); return
        try:
            data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
            self._json(analyze(data.get("items", [])))
        except Exception as e:
            self.send_error(400, str(e))
    def log_message(self, *a):
        pass

def main(argv=None):
    raw = list(sys.argv[1:] if argv is None else argv)
    args, i = [], 0
    while i < len(raw):
        if raw[i] == "--lang":
            i += 2; continue
        args.append(raw[i]); i += 1
    cmd = args[0] if args else "demo"
    if cmd in ("--version", "version"):
        print("ara1678 1.0.0")
    elif cmd == "demo":
        print(json.dumps(demo(), indent=2, ensure_ascii=False))
    elif cmd == "analyze":
        if len(args) < 2:
            print("usage: analyze <items.json>", file=sys.stderr); return 2
        with open(args[1], encoding="utf-8") as f:
            print(json.dumps(analyze(json.load(f).get("items", [])), indent=2, ensure_ascii=False))
    elif cmd == "grafico":
        if len(args) > 1:
            with open(args[1], "w", encoding="utf-8") as f: f.write(grafico())
        else:
            sys.stdout.write(grafico())
    elif cmd == "serve":
        print(f"ara1678 Hydrogen and Fuels Notebook at http://127.0.0.1:{PORT}")
        HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
    else:
        print("commands: demo | analyze <file> | grafico [path] | serve | --version", file=sys.stderr); return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
