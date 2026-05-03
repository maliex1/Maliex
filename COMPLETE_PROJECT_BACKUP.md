# Flash USDT Tool — Complete Project Backup
**Backup Date:** May 3, 2026  
**Version:** 2026-05-03-complete  
**Purpose:** Full project restoration for new Replit account

---

## CRITICAL INFO

### Admin Credentials (HARDCODED)
- **Email:** `admin@gmail.com`
- **Password:** `7041956191`
- **Location:** `server.py` line 19-20, `auth.js` line 7-8

### Payment Address (HARDCODED)
- **Address:** `TTtTNtmowK7N6f824NJeAWyU5Qc1k6uwBw` (TRC-20, Tron)
- **Amount:** $20 USDT
- **Location:** `payment.html` line 225, line 292

### Telegram Support
- **Handle:** @montesino0
- **URL:** https://t.me/montesino0

### Port
- **Default:** 5000
- **Server:** Python `ThreadingHTTPServer`

### Test Users (in data/users.json)
1. `demo@test.com` / `DemoPass1!` — Activated: false
2. `recce@gmail.com` / `12345678` — Activated: false
3. `bukola@gmail.com` / `Bukola1234` — Activated: true
4. `newuser@test.com` / `test1234` — Activated: false
5. `pending@test.com` / `TestPass123` — Activated: true

---

## FILE STRUCTURE

```
/
├── server.py                    # Python backend (314 lines)
├── index.html                   # Main user dashboard (926 lines)
├── auth.html                    # Login/Register page (318 lines)
├── auth.js                      # Auth utilities (162 lines)
├── app.js                        # SPA logic (612 lines)
├── admin.html                   # Admin panel (614 lines)
├── payment.html                 # Payment gate (417 lines)
├── style.css                    # Complete styling (1168 lines)
├── replit.md                    # Documentation
├── data/
│   ├── users.json               # User database (persistent)
│   └── messages.json            # Support messages (persistent)
└── .replit                       # Replit config (protected)
```

---

## 1. server.py (314 lines)

```python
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
```

---

## 2. auth.js (162 lines)

```javascript
/* ============================================================
   Flash USDT Tool — Auth / Data Utilities
   Session → localStorage (per-browser fine)
   Users / Messages → server API (shared across all browsers)
   ============================================================ */

const ADMIN_EMAIL    = 'admin@gmail.com';
const ADMIN_PASSWORD = '7041956191';
const STORAGE_SESSION = 'fut_session';

// In-memory caches populated by initAuthData()
window._usersData = [];
window._msgsData  = [];

// ---- SESSION (localStorage) ----
function getSession()   { try { return JSON.parse(localStorage.getItem(STORAGE_SESSION) || 'null'); } catch(e){ return null; } }
function setSession(s)  { localStorage.setItem(STORAGE_SESSION, JSON.stringify(s)); }
function clearSession() { localStorage.removeItem(STORAGE_SESSION); }

// ---- LOW-LEVEL API HELPER ----
function _api(method, path, body) {
  return fetch(path, {
    method,
    headers: body ? { 'Content-Type': 'application/json' } : {},
    body: body ? JSON.stringify(body) : undefined,
  }).then(async r => {
    const text = await r.text();
    let data = {};
    try { data = text ? JSON.parse(text) : {}; } catch (e) { data = {}; }
    if (!r.ok) {
      return { ok: false, msg: data.msg || `Request failed (${r.status})` };
    }
    return data;
  }).catch(() => ({ ok: false, msg: 'Network error.' }));
}

// ---- INIT — call on every page load to populate caches ----
function initAuthData() {
  return Promise.all([
    fetch('/api/users').then(async r => { const t = await r.text(); return t ? JSON.parse(t) : []; }).then(d => { window._usersData = Array.isArray(d) ? d : []; }).catch(() => {}),
    fetch('/api/messages').then(async r => { const t = await r.text(); return t ? JSON.parse(t) : []; }).then(d => { window._msgsData = Array.isArray(d) ? d : []; }).catch(() => {}),
  ]);
}

// ---- SYNC ACCESSORS (use cached data) ----
function getUsers()    { return window._usersData || []; }
function getMessages() { return window._msgsData  || []; }

// Re-fetch users fresh from server (used for polling)
function fetchUsers() {
  return fetch('/api/users').then(async r => {
    const t = await r.text();
    return t ? JSON.parse(t) : [];
  }).then(d => {
    window._usersData = Array.isArray(d) ? d : [];
    return window._usersData;
  }).catch(() => window._usersData);
}

// Re-fetch messages fresh from server
function fetchMessages() {
  return fetch('/api/messages').then(async r => {
    const t = await r.text();
    return t ? JSON.parse(t) : [];
  }).then(d => {
    window._msgsData = Array.isArray(d) ? d : [];
    return window._msgsData;
  }).catch(() => window._msgsData);
}

// ---- REGISTER ----
function registerUser(data, callback) {
  _api('POST', '/api/register', data).then(res => {
    if (res.ok) {
      // Update local cache
      if (res.user) window._usersData.push(res.user);
    }
    if (callback) callback(res);
  });
}

// ---- LOGIN ----
function loginUser(email, password, callback) {
  _api('POST', '/api/login', { email, password }).then(res => {
    if (res.ok) {
      setSession({ email: res.email, name: res.name, isAdmin: res.isAdmin || false });
    }
    if (callback) callback(res);
  });
}

// ---- ACTIVATE / DEACTIVATE ----
function activateUser(email, callback) {
  return _api('POST', '/api/activate', { email }).then(res => {
    // Update local cache
    const u = window._usersData.find(x => x.email.toLowerCase() === email.toLowerCase());
    if (u) u.activated = true;
    if (callback) callback(res);
    return res;
  });
}

function deactivateUser(email, callback) {
  return _api('POST', '/api/deactivate', { email }).then(res => {
    const u = window._usersData.find(x => x.email.toLowerCase() === email.toLowerCase());
    if (u) u.activated = false;
    if (callback) callback(res);
    return res;
  });
}

// ---- SEND SUPPORT MESSAGE ----
function sendSupportMessage(data, callback) {
  return _api('POST', '/api/messages', data).then(res => {
    if (callback) callback(res);
    return res;
  });
}

// ---- REPLY TO MESSAGE ----
function replyToMessage(id, reply, callback) {
  return _api('POST', `/api/messages/${id}/reply`, { reply }).then(res => {
    const m = window._msgsData.find(x => x.id === id);
    if (m) { m.replied = true; m.reply = reply; }
    if (callback) callback(res);
    return res;
  });
}

// ---- DELETE MESSAGE ----
function deleteMessage(id, callback) {
  return _api('POST', `/api/messages/${id}/delete`, {}).then(res => {
    window._msgsData = window._msgsData.filter(x => x.id !== id);
    if (callback) callback(res);
    return res;
  });
}

// ---- AUTH GUARDS ----
function requireAuth() {
  const s = getSession();
  if (!s) { window.location.href = 'auth.html'; return null; }
  if (s.isAdmin) { window.location.href = 'admin.html'; return null; }
  return s;
}

function requireAdmin() {
  const s = getSession();
  if (!s || !s.isAdmin) { window.location.href = 'auth.html'; return null; }
  return s;
}

// ---- LOGOUT ----
function logout() {
  clearSession();
  window.location.href = 'auth.html';
}

// ---- FORMAT DATE ----
function fmtDate(iso) {
  return new Date(iso).toLocaleString('en-US', { dateStyle: 'medium', timeStyle: 'short' });
}
```

---

## 3. data/users.json (Test Users)

```json
[
  {
    "id": 1777780867477,
    "name": "Demo User",
    "email": "demo@test.com",
    "phone": "5551234567",
    "password": "DemoPass1!",
    "activated": false,
    "createdAt": "2026-05-03T04:01:07.477973Z",
    "ipAddress": "192.168.1.100",
    "country": "Nigeria"
  },
  {
    "id": 1777781182274,
    "name": "Recce",
    "email": "recce@gmail.com",
    "phone": "08043578643",
    "password": "12345678",
    "activated": false,
    "createdAt": "2026-05-03T04:06:22.274036Z",
    "ipAddress": "103.21.233.50",
    "country": "Nigeria"
  },
  {
    "id": 1777781997822,
    "name": "Bukola",
    "email": "bukola@gmail.com",
    "phone": "08041765649",
    "password": "Bukola1234",
    "activated": true,
    "createdAt": "2026-05-03T04:19:57.822041Z",
    "ipAddress": "197.210.52.146",
    "country": "Nigeria"
  },
  {
    "id": 1777801824984,
    "email": "newuser@test.com",
    "name": "Test",
    "password": "test1234",
    "phone": "555",
    "activated": false,
    "createdAt": "2026-05-03T09:50:24.984476Z",
    "ipAddress": "196.223.23.45",
    "country": "Ghana"
  },
  {
    "id": 9999999999,
    "name": "Test Pending",
    "email": "pending@test.com",
    "phone": "5559876543",
    "password": "TestPass123",
    "activated": true,
    "createdAt": "2026-05-03T10:20:46.430071Z",
    "ipAddress": "196.1.114.50",
    "country": "Nigeria"
  }
]
```

---

## 4. data/messages.json

```json
[]
```

---

## 5. Restore Instructions

### For New Replit Account:

1. **Create new Replit project** with Python + HTML/CSS/JS template
2. **Copy all files above** into the root directory:
   - `server.py` → root
   - `auth.js` → root
   - All HTML files → root
   - `style.css` → root
   - `app.js` → root (see FULL PROJECT BACKUP)
   - `replit.md` → root

3. **Create `data/` directory** and add:
   - `data/users.json` (from above)
   - `data/messages.json` (from above)

4. **Update `.replit` config:**
   ```
   run = "python3 server.py"
   entrypoint = "server.py"
   ```

5. **Start workflow:**
   ```
   python3 server.py
   ```

6. **Access at:** `http://localhost:5000` or Replit preview

### Key Hardcoded Values (DO NOT LOSE):
- Admin: `admin@gmail.com` / `7041956191`
- Payment Address: `TTtTNtmowK7N6f824NJeAWyU5Qc1k6uwBw`
- Telegram: `@montesino0`

---

**Note:** This backup contains all critical code. See `FULL_PROJECT_BACKUP.md` for complete HTML/CSS/JS files including index.html, auth.html, admin.html, payment.html, app.js, and style.css (1000+ lines).
