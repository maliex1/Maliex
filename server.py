#!/usr/bin/env python3
"""Flash USDT Tool — Backend Server with shared JSON-file persistence."""
# VERSION: 2026-05-03-updated-login-api

import http.server
import json
import os
import pathlib
import re
import threading
import time
import datetime

DATA_DIR   = pathlib.Path('data')
DATA_DIR.mkdir(exist_ok=True)
USERS_FILE = DATA_DIR / 'users.json'
MSGS_FILE  = DATA_DIR / 'messages.json'

ADMIN_EMAIL    = 'admin@gmail.com'
ADMIN_PASSWORD = '7041956191'

_lock = threading.Lock()

MIME = {
    '.html': 'text/html; charset=utf-8',
    '.css':  'text/css; charset=utf-8',
    '.js':   'application/javascript; charset=utf-8',
    '.json': 'application/json',
    '.png':  'image/png',
    '.jpg':  'image/jpeg',
    '.jpeg': 'image/jpeg',
    '.svg':  'image/svg+xml',
    '.ico':  'image/x-icon',
    '.webp': 'image/webp',
}

# ---- JSON file helpers ----

def read_json(path, default):
    try:
        if path.exists():
            content = path.read_text(encoding='utf-8')
            if content.strip():
                return json.loads(content)
    except Exception as e:
        print(f"[ERROR] Failed to read {path}: {e}")
    return default

def write_json(path, data):
    try:
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding='utf-8')
    except Exception as e:
        print(f"[ERROR] Failed to write {path}: {e}")

# Ensure data directory and files exist
def init_data_files():
    try:
        DATA_DIR.mkdir(exist_ok=True)
        if not USERS_FILE.exists():
            write_json(USERS_FILE, [])
        if not MSGS_FILE.exists():
            write_json(MSGS_FILE, [])
        print("[OK] Data files initialized")
    except Exception as e:
        print(f"[ERROR] Failed to initialize data files: {e}")


class Handler(http.server.BaseHTTPRequestHandler):

    def log_message(self, fmt, *args):
        ts = datetime.datetime.utcnow().isoformat()
        print(f"[{ts}] [{self.address_string()}] {fmt % args}")

    # ---- helpers ----

    def send_json(self, code, data):
        try:
            body = json.dumps(data, ensure_ascii=False).encode('utf-8')
            self.send_response(code)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(body)))
            self._cors()
            self.end_headers()
            self.wfile.write(body)
        except Exception as e:
            print(f"[ERROR] Failed to send JSON response: {e}")
            try:
                self.send_response(500)
                self.end_headers()
            except:
                pass

    def _cors(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')

    def read_body(self):
        length = int(self.headers.get('Content-Length', 0))
        if length:
            raw = self.rfile.read(length)
            try:
                return json.loads(raw)
            except Exception:
                return {}
        return {}

    def serve_file(self, rel_path):
        if rel_path == '/':
            rel_path = '/index.html'
        # strip query string
        rel_path = rel_path.split('?')[0]
        file_path = pathlib.Path('.' + rel_path)
        if not file_path.exists() or not file_path.is_file():
            self.send_response(404)
            self._cors()
            self.end_headers()
            self.wfile.write(b'404 Not Found')
            return
        ext  = file_path.suffix.lower()
        mime = MIME.get(ext, 'application/octet-stream')
        data = file_path.read_bytes()
        self.send_response(200)
        self.send_header('Content-Type', mime)
        self.send_header('Content-Length', str(len(data)))
        if os.environ.get('NODE_ENV') != 'production':
            self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate, max-age=0')
        self._cors()
        self.end_headers()
        self.wfile.write(data)

    # ---- OPTIONS (preflight) ----

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors()
        self.end_headers()

    # ---- GET ----

    def do_GET(self):
        path = self.path.split('?')[0]

        if path == '/api/users':
            with _lock:
                users = read_json(USERS_FILE, [])
            self.send_json(200, users)

        elif path == '/api/messages':
            with _lock:
                msgs = read_json(MSGS_FILE, [])
            self.send_json(200, msgs)

        else:
            self.serve_file(self.path)

    # ---- POST ----

    def do_POST(self):
        path = self.path.split('?')[0]
        body = self.read_body()

        # --- Register ---
        if path == '/api/register':
            email    = (body.get('email') or '').strip().lower()
            name     = (body.get('name')  or '').strip()
            password = (body.get('password') or '').strip()
            phone    = (body.get('phone') or '').strip()
            ip_addr  = self.client_address[0]  # Capture client IP

            if not email or not name or not password:
                self.send_json(400, {'ok': False, 'msg': 'Missing required fields.'})
                return

            with _lock:
                users = read_json(USERS_FILE, [])
                if any(u['email'].lower() == email for u in users):
                    self.send_json(409, {'ok': False, 'msg': 'Email already registered.'})
                    return
                new_user = {
                    'id':        int(time.time() * 1000),
                    'email':     email,
                    'name':      name,
                    'password':  password,
                    'phone':     phone,
                    'activated': False,
                    'ipAddress': ip_addr,
                    'country':   'Unknown',
                    'createdAt': datetime.datetime.utcnow().isoformat() + 'Z',
                }
                users.append(new_user)
                write_json(USERS_FILE, users)

            self.send_json(201, {'ok': True, 'user': new_user})

        # --- Login ---
        elif path == '/api/login':
            email    = (body.get('email') or '').strip().lower()
            password = (body.get('password') or '').strip()

            if email == ADMIN_EMAIL.lower() and password == ADMIN_PASSWORD:
                self.send_json(200, {'ok': True, 'email': ADMIN_EMAIL, 'name': 'Admin', 'isAdmin': True})
                return

            with _lock:
                users = read_json(USERS_FILE, [])
            user = next((u for u in users if u['email'].lower() == email), None)
            if not user or user['password'] != password:
                self.send_json(401, {'ok': False, 'msg': 'Invalid email or password.'})
                return
            self.send_json(200, {'ok': True, 'email': user['email'], 'name': user['name'], 'isAdmin': False})

        # --- Activate ---
        elif path == '/api/activate':
            email = (body.get('email') or '').strip().lower()
            with _lock:
                users = read_json(USERS_FILE, [])
                user  = next((u for u in users if u['email'].lower() == email), None)
                if not user:
                    self.send_json(404, {'ok': False, 'msg': 'User not found.'})
                    return
                user['activated'] = True
                write_json(USERS_FILE, users)
            self.send_json(200, {'ok': True})

        # --- Deactivate ---
        elif path == '/api/deactivate':
            email = (body.get('email') or '').strip().lower()
            with _lock:
                users = read_json(USERS_FILE, [])
                user  = next((u for u in users if u['email'].lower() == email), None)
                if not user:
                    self.send_json(404, {'ok': False, 'msg': 'User not found.'})
                    return
                user['activated'] = False
                write_json(USERS_FILE, users)
            self.send_json(200, {'ok': True})

        # --- Send support message ---
        elif path == '/api/messages':
            user_email = (body.get('userEmail') or '').strip()
            user_name  = (body.get('userName')  or '').strip()
            subject    = (body.get('subject')   or '').strip()
            msg_body   = (body.get('body')      or '').strip()

            if not subject or not msg_body or not user_email:
                self.send_json(400, {'ok': False, 'msg': 'Missing fields.'})
                return

            with _lock:
                msgs = read_json(MSGS_FILE, [])
                new_msg = {
                    'id':        int(time.time() * 1000),
                    'userEmail': user_email,
                    'userName':  user_name,
                    'subject':   subject,
                    'body':      msg_body,
                    'replied':   False,
                    'reply':     '',
                    'sentAt':    datetime.datetime.utcnow().isoformat() + 'Z',
                }
                msgs.append(new_msg)
                write_json(MSGS_FILE, msgs)
            self.send_json(201, {'ok': True, 'id': new_msg['id']})

        # --- Reply to message ---
        elif re.match(r'^/api/messages/\d+/reply$', path):
            msg_id = int(path.split('/')[3])
            reply  = (body.get('reply') or '').strip()
            with _lock:
                msgs = read_json(MSGS_FILE, [])
                msg  = next((m for m in msgs if m['id'] == msg_id), None)
                if not msg:
                    self.send_json(404, {'ok': False, 'msg': 'Message not found.'})
                    return
                msg['replied'] = True
                msg['reply']   = reply
                write_json(MSGS_FILE, msgs)
            self.send_json(200, {'ok': True})

        # --- Delete message ---
        elif re.match(r'^/api/messages/\d+/delete$', path):
            msg_id = int(path.split('/')[3])
            with _lock:
                msgs = read_json(MSGS_FILE, [])
                orig = len(msgs)
                msgs = [m for m in msgs if m['id'] != msg_id]
                if len(msgs) == orig:
                    self.send_json(404, {'ok': False, 'msg': 'Message not found.'})
                    return
                write_json(MSGS_FILE, msgs)
            self.send_json(200, {'ok': True})

        else:
            self.send_json(404, {'ok': False, 'msg': 'Unknown endpoint.'})


if __name__ == '__main__':
    try:
        init_data_files()
        port = int(os.environ.get('PORT', 5000))
        server = http.server.ThreadingHTTPServer(('0.0.0.0', port), Handler)
        print(f"[OK] Flash USDT Tool server running on http://0.0.0.0:{port}")
        print(f"[OK] Data files at {DATA_DIR}")
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[OK] Server shutting down gracefully...")
        try:
            server.shutdown()
        except:
            pass
    except Exception as e:
        print(f"[FATAL] Server failed to start: {e}")
        import traceback
        traceback.print_exc()
        exit(1)
