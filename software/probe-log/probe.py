#!/usr/bin/env python3
"""Probe log: a guided continuity-test recorder. Standard library only.

    python3 probe.py          this computer only
    python3 probe.py --lan    also reachable from a phone on the same network
"""
import argparse, json, os, re, secrets, shutil, socket, subprocess
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, unquote, urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))


def make_handler(results_path, photo_dir, token):
    def load():
        if not os.path.exists(results_path):
            return {'rev': 0, 'connectors': [], 'results': {}}
        with open(results_path) as f:
            return json.load(f)

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def send(self, code, body, kind='application/json'):
            if not isinstance(body, bytes):
                body = json.dumps(body).encode()
            self.send_response(code)
            self.send_header('Content-Type', kind)
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-store')
            self.end_headers()
            self.wfile.write(body)

        def route(self):
            url = urlparse(self.path)
            ok = not token or parse_qs(url.query).get('k', [''])[0] == token
            if not ok:
                self.send(403, {'error': 'open the link printed by probe.py'})
            return url.path, ok

        def body(self):
            n = int(self.headers.get('Content-Length', 0))
            if n > 30_000_000:
                raise ValueError('too large')
            return self.rfile.read(n)

        def do_GET(self):
            path, ok = self.route()
            if not ok:
                return
            files = {'/': ('index.html', 'text/html; charset=utf-8'), '/plan.js': ('plan.js', 'text/javascript'),
                     '/map': ('map.html', 'text/html; charset=utf-8')}
            if path in files:
                name, kind = files[path]
                with open(os.path.join(HERE, name), 'rb') as f:
                    return self.send(200, f.read(), kind)
            if path == '/state':
                return self.send(200, load())
            if path.startswith('/photo/'):
                p = os.path.join(photo_dir, os.path.basename(unquote(path[7:])))
                if os.path.isfile(p):
                    with open(p, 'rb') as f:
                        return self.send(200, f.read(), 'image/jpeg')
            self.send(404, {'error': 'not found'})

        def do_PUT(self):
            path, ok = self.route()
            if not ok:
                return
            if path != '/state':
                return self.send(404, {'error': 'not found'})
            new = json.loads(self.body())
            old = load()
            if new.get('rev') != old['rev']:          # another device saved first
                return self.send(409, old)
            new['rev'] += 1
            os.makedirs(os.path.dirname(results_path), exist_ok=True)
            with open(results_path + '.tmp', 'w') as f:
                json.dump(new, f, indent=1)
            os.replace(results_path + '.tmp', results_path)
            self.send(200, {'rev': new['rev']})

        def do_POST(self):
            path, ok = self.route()
            if not ok:
                return
            if not path.startswith('/photo/'):
                return self.send(404, {'error': 'not found'})
            name = re.sub(r'[^A-Za-z0-9._-]', '-', unquote(path[7:])).lstrip('.') or 'photo'
            os.makedirs(photo_dir, exist_ok=True)
            stem, ext = os.path.splitext(name)
            n = 1
            while os.path.exists(os.path.join(photo_dir, name)):   # never overwrite a photo
                n += 1
                name = f'{stem}-{n}{ext}'
            with open(os.path.join(photo_dir, name), 'wb') as f:
                f.write(self.body())
            self.send(200, {'name': name})

    return Handler


def print_qr(url):
    """Draw the link as a QR code in the terminal, using qrencode (libqrencode) if it is installed."""
    if not shutil.which('qrencode'):
        print('no QR code: install qrencode (brew install qrencode, or apt install qrencode)', flush=True)
        return
    # The link goes in on stdin so the token does not show in the process list.
    subprocess.run(['qrencode', '-t', 'ANSIUTF8', '-m', '2'], input=url.encode(), check=False)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--lan', action='store_true', help='listen on the local network (token protected)')
    ap.add_argument('--port', type=int, default=8770)
    ap.add_argument('--results', default=os.path.join(REPO, 'hardware', 'pinouts', 'power-trace.json'))
    # Photos stay out of the public repo until someone has checked them.
    ap.add_argument('--photos', default=os.path.join(REPO, '..', 'myrmidon-private', 'data', 'probe-photos'))
    a = ap.parse_args()
    token = secrets.token_urlsafe(8) if a.lan else ''
    host = 'localhost'
    if a.lan:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(('10.255.255.255', 1))          # sends nothing; picks the LAN address
            host = s.getsockname()[0]
    server = ThreadingHTTPServer(('0.0.0.0' if a.lan else '127.0.0.1', a.port),
                                 make_handler(a.results, a.photos, token))
    url = f'http://{host}:{a.port}/' + (f'?k={token}' if token else '')
    if a.lan:                                          # a localhost link is no use to a phone
        print_qr(url)
    print(f'open {url}', flush=True)
    print(f'results: {os.path.normpath(a.results)}\nphotos:  {os.path.normpath(a.photos)}', flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
