"""Read-only loopback demo; explicit routes, no arbitrary filesystem serving."""
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
ROUTES={'/':('web/index.html','text/html'),'/app.js':('web/app.js','text/javascript'),'/style.css':('web/style.css','text/css'),'/replays.json':('results/replays.json','application/json'),'/benchmark.json':('results/benchmark.json','application/json'),'/model.json':('results/model.json','application/json')}
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        route=ROUTES.get(self.path)
        if not route:self.send_error(404);return
        body=(ROOT/route[0]).read_bytes();self.send_response(200);self.send_header('Content-Type',route[1]+'; charset=utf-8');self.send_header('Content-Length',str(len(body)));self.send_header('X-Content-Type-Options','nosniff');self.send_header('Content-Security-Policy',"default-src 'self'; object-src 'none'; frame-ancestors 'none'");self.end_headers();self.wfile.write(body)
    def log_message(self,*args):pass
def create_server(port=8770):return ThreadingHTTPServer(('127.0.0.1',port),Handler)
if __name__=='__main__':
    with create_server() as server:
        print('FieldZero: http://127.0.0.1:8770',flush=True)
        try:server.serve_forever()
        except KeyboardInterrupt:pass
