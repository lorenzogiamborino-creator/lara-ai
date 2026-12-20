"""Local-only development server for Nexo. Not a public deployment server."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib import request, error

MODEL = 'qwen3.6:35b-a3b'
ROOT = Path(__file__).resolve().parent
MAX_BODY = 128 * 1024
PORT = 8765
class Handler(BaseHTTPRequestHandler):
    def valid_host(self):
        return self.headers.get('Host', '') in (f'localhost:{PORT}', f'127.0.0.1:{PORT}')
    def respond(self, status, data, typ='application/json; charset=utf-8'):
        self.send_response(status); self.send_header('Content-Type', typ); self.send_header('Cache-Control', 'no-store'); self.send_header('X-Content-Type-Options', 'nosniff'); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if not self.valid_host(): return self.respond(403,b'{}')
        if self.path not in ('/', '/index.html'): return self.respond(404,b'{}')
        return self.respond(200,(ROOT/'index.html').read_bytes(),'text/html; charset=utf-8')
    def do_POST(self):
        if not self.valid_host(): return self.respond(403,b'{}')
        if self.headers.get('Origin') not in (f'http://localhost:{PORT}', f'http://127.0.0.1:{PORT}'): return self.respond(403,b'{}')
        if self.path != '/api/chat': return self.respond(404,b'{}')
        try:
            length=int(self.headers.get('Content-Length','0'))
            if length < 1 or length > MAX_BODY: return self.respond(413,b'{}')
            data=json.loads(self.rfile.read(length)); messages=data['messages']
            if not isinstance(messages,list) or not 1 <= len(messages) <= 100: raise ValueError('messages')
            for m in messages:
                if not isinstance(m,dict) or m.get('role') not in ('user','assistant') or not isinstance(m.get('content'),str) or len(m['content'])>20000: raise ValueError('message')
            prompt=[{'role':'system','content':'Sos un asistente útil y honesto. Respondé en español argentino salvo que te pidan otro idioma. El proyecto fue creado por Lorenzo Giamborino, Instagram @lologiambo. No digas que buscaste en internet si no lo hiciste.'}]+messages
            payload=json.dumps({'model':MODEL,'messages':prompt,'stream':False}).encode()
            req=request.Request('http://127.0.0.1:11434/api/chat',data=payload,headers={'Content-Type':'application/json'})
            with request.urlopen(req,timeout=300) as res: result=json.load(res)
            reply=result['message']['content']
            return self.respond(200,json.dumps({'reply':reply}).encode())
        except (ValueError, KeyError, TypeError, json.JSONDecodeError): return self.respond(400,b'{"error":"Solicitud invalida"}')
        except (error.URLError,TimeoutError): return self.respond(503,b'{"error":"Motor Ollama no disponible"}')
HTTPServer(('127.0.0.1', PORT),Handler).serve_forever()
