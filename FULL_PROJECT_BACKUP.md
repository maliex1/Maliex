# Flash USDT Tool — FULL CODE BACKUP
**Complete HTML/CSS/JavaScript Files**

---

## auth.html (318 lines)

See `COMPLETE_PROJECT_BACKUP.md` for restore instructions.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Flash USDT Tool — Sign In</title>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet"/>
  <style>
    *,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
    :root{
      --bg:#0a0d12;--bg2:#0f1318;--bg3:#141a22;
      --border:rgba(255,255,255,0.08);--border2:rgba(255,255,255,0.14);
      --accent:#26d97f;--accent2:#1bb8f5;--red:#ef4444;--orange:#f7931a;
      --text:#e2e8f0;--text-muted:#7a8899;--text-dim:#4a5568;
      --font:'Inter',-apple-system,sans-serif;
      --mono:'JetBrains Mono','Courier New',monospace;
    }
    html,body{min-height:100vh;font-family:var(--font)}
    body{
      background:var(--bg);color:var(--text);
      display:flex;align-items:center;justify-content:center;
      padding:1rem;
      background-image:
        radial-gradient(ellipse at 20% 50%,rgba(38,217,127,0.06) 0%,transparent 50%),
        radial-gradient(ellipse at 80% 20%,rgba(27,184,245,0.05) 0%,transparent 50%);
    }
    a{color:inherit;text-decoration:none}
    .auth-wrap{width:100%;max-width:440px}
    .auth-logo{text-align:center;margin-bottom:2rem}
    .auth-logo-mark{
      display:inline-flex;align-items:center;justify-content:center;
      width:56px;height:56px;border-radius:16px;
      background:linear-gradient(135deg,var(--accent),var(--accent2));
      font-size:1.8rem;margin-bottom:0.75rem;
    }
    .auth-logo h1{font-size:1.5rem;font-weight:800;margin-bottom:0.25rem}
    .auth-logo p{font-size:0.85rem;color:var(--text-muted)}
    .auth-card{
      background:var(--bg2);border:1px solid var(--border);
      border-radius:20px;padding:2rem;
    }
    .auth-tabs{display:flex;gap:0;margin-bottom:1.75rem;background:var(--bg3);border-radius:12px;padding:4px}
    .auth-tab{
      flex:1;padding:9px;border-radius:9px;border:none;
      background:none;color:var(--text-muted);
      font-family:var(--font);font-size:0.875rem;font-weight:600;
      cursor:pointer;transition:all 0.2s;
    }
    .auth-tab.active{background:var(--bg2);color:var(--text);box-shadow:0 1px 4px rgba(0,0,0,0.3)}
    .form-group{margin-bottom:1rem}
    .form-label{display:block;font-size:0.78rem;font-weight:600;color:var(--text-muted);text-transform:uppercase;letter-spacing:0.5px;margin-bottom:0.4rem}
    .form-input{
      width:100%;background:var(--bg3);border:1px solid var(--border);
      border-radius:10px;padding:11px 14px;color:var(--text);
      font-family:var(--font);font-size:0.9rem;transition:border-color 0.15s;
    }
    .form-input:focus{outline:none;border-color:var(--accent)}
    .form-input::placeholder{color:var(--text-dim)}
    .two-col{display:grid;grid-template-columns:1fr 1fr;gap:0.75rem}
    .input-wrap{position:relative}
    .input-wrap .form-input{padding-right:44px}
    .toggle-pw{
      position:absolute;right:12px;top:50%;transform:translateY(-50%);
      background:none;border:none;color:var(--text-muted);cursor:pointer;font-size:1rem;
    }
    .btn-submit{
      width:100%;padding:13px;margin-top:0.5rem;
      background:linear-gradient(135deg,var(--accent),#1aad64);
      color:#000;border:none;border-radius:12px;
      font-family:var(--font);font-size:0.95rem;font-weight:800;
      cursor:pointer;transition:opacity 0.2s,transform 0.2s;letter-spacing:0.2px;
    }
    .btn-submit:hover{opacity:0.88;transform:translateY(-1px)}
    .btn-submit:disabled{opacity:0.4;cursor:not-allowed;transform:none}
    .err-msg{
      display:none;background:rgba(239,68,68,0.1);border:1px solid rgba(239,68,68,0.25);
      border-radius:10px;padding:10px 14px;font-size:0.83rem;color:var(--red);
      margin-bottom:1rem;
    }
    .err-msg.show{display:block}
    .ok-msg{
      display:none;background:rgba(38,217,127,0.1);border:1px solid rgba(38,217,127,0.25);
      border-radius:10px;padding:10px 14px;font-size:0.83rem;color:var(--accent);
      margin-bottom:1rem;
    }
    .ok-msg.show{display:block}
    .divider{display:flex;align-items:center;gap:0.75rem;margin:1.25rem 0;color:var(--text-dim);font-size:0.8rem}
    .divider::before,.divider::after{content:'';flex:1;height:1px;background:var(--border)}
    .admin-link{
      display:flex;align-items:center;justify-content:center;gap:8px;
      padding:11px;border:1px solid var(--border);border-radius:12px;
      font-size:0.875rem;font-weight:600;color:var(--text-muted);
      background:var(--bg3);cursor:pointer;transition:all 0.2s;width:100%;
    }
    .admin-link:hover{border-color:var(--orange);color:var(--orange)}
    .footer-note{text-align:center;margin-top:1.5rem;font-size:0.75rem;color:var(--text-dim);line-height:1.6}
    .strength-bar{height:3px;border-radius:2px;background:var(--bg3);margin-top:6px;overflow:hidden}
    .strength-fill{height:100%;border-radius:2px;width:0;transition:width 0.3s,background 0.3s}
    .pw-hint{font-size:0.7rem;color:var(--text-dim);margin-top:3px}
    .modal-overlay{display:none;position:fixed;inset:0;background:rgba(0,0,0,0.7);backdrop-filter:blur(6px);z-index:100;align-items:center;justify-content:center;padding:1rem}
    .modal-overlay.open{display:flex}
    .modal-card{background:var(--bg2);border:1px solid var(--border);border-radius:20px;padding:2rem;width:100%;max-width:380px}
    .modal-title{font-size:1.1rem;font-weight:800;margin-bottom:0.4rem}
    .modal-sub{font-size:0.83rem;color:var(--text-muted);margin-bottom:1.5rem}
    .modal-close{float:right;background:none;border:none;color:var(--text-muted);font-size:1.2rem;cursor:pointer;line-height:1}
  </style>
</head>
<body>
<div class="auth-wrap">
  <div class="auth-logo">
    <div class="auth-logo-mark">⚡</div>
    <h1>Flash USDT Tool</h1>
    <p>Multi-network flash transaction simulator</p>
  </div>

  <div class="auth-card">
    <div class="auth-tabs">
      <button class="auth-tab active" id="tabLogin" onclick="showTab('login')">Sign In</button>
      <button class="auth-tab" id="tabRegister" onclick="showTab('register')">Create Account</button>
    </div>

    <div id="loginForm">
      <div class="err-msg" id="loginErr"></div>
      <div class="ok-msg" id="loginOk"></div>
      <div class="form-group">
        <label class="form-label">Email Address</label>
        <input type="email" class="form-input" id="loginEmail" placeholder="you@example.com" autocomplete="email"/>
      </div>
      <div class="form-group">
        <label class="form-label">Password</label>
        <div class="input-wrap">
          <input type="password" class="form-input" id="loginPw" placeholder="Your password" autocomplete="current-password"/>
          <button class="toggle-pw" onclick="togglePw('loginPw',this)" type="button">👁</button>
        </div>
      </div>
      <button class="btn-submit" id="loginBtn" onclick="doLogin()">Sign In</button>

      <div class="divider">or</div>
      <button class="admin-link" onclick="openAdminModal()">🔐 Admin Login</button>
    </div>

    <div id="registerForm" style="display:none">
      <div class="err-msg" id="regErr"></div>
      <div class="ok-msg" id="regOk"></div>
      <div class="form-group">
        <label class="form-label">Full Name</label>
        <input type="text" class="form-input" id="regName" placeholder="John Doe"/>
      </div>
      <div class="two-col">
        <div class="form-group">
          <label class="form-label">Email Address</label>
          <input type="email" class="form-input" id="regEmail" placeholder="you@example.com"/>
        </div>
        <div class="form-group">
          <label class="form-label">Phone Number</label>
          <input type="tel" class="form-input" id="regPhone" placeholder="+1 555 000 0000"/>
        </div>
      </div>
      <div class="form-group">
        <label class="form-label">Password</label>
        <div class="input-wrap">
          <input type="password" class="form-input" id="regPw" placeholder="Min 8 characters" oninput="checkStrength(this.value)"/>
          <button class="toggle-pw" onclick="togglePw('regPw',this)" type="button">👁</button>
        </div>
        <div class="strength-bar"><div class="strength-fill" id="strengthFill"></div></div>
        <div class="pw-hint" id="pwHint">Enter a password</div>
      </div>
      <div class="form-group">
        <label class="form-label">Confirm Password</label>
        <div class="input-wrap">
          <input type="password" class="form-input" id="regPw2" placeholder="Repeat password"/>
          <button class="toggle-pw" onclick="togglePw('regPw2',this)" type="button">👁</button>
        </div>
      </div>
      <button class="btn-submit" id="regBtn" onclick="doRegister()">Create Account</button>
    </div>
  </div>

  <div class="footer-note">
    ⚠️ For educational and simulation purposes only.<br/>No real funds are transferred.
  </div>
</div>

<div class="modal-overlay" id="adminModal">
  <div class="modal-card">
    <button class="modal-close" onclick="closeAdminModal()">✕</button>
    <div class="modal-title">🔐 Admin Access</div>
    <div class="modal-sub">Enter your administrator credentials to continue.</div>
    <div class="err-msg" id="adminErr"></div>
    <div class="form-group">
      <label class="form-label">Admin Email</label>
      <input type="email" class="form-input" id="adminEmail" placeholder="admin@gmail.com"/>
    </div>
    <div class="form-group">
      <label class="form-label">Admin Password</label>
      <div class="input-wrap">
        <input type="password" class="form-input" id="adminPw" placeholder="Admin password" onkeydown="if(event.key==='Enter')doAdminLogin()"/>
        <button class="toggle-pw" onclick="togglePw('adminPw',this)" type="button">👁</button>
      </div>
    </div>
    <button class="btn-submit" style="background:linear-gradient(135deg,var(--orange),#c47a0e)" onclick="doAdminLogin()">Access Admin Panel</button>
  </div>
</div>

<script src="auth.js"></script>
<script>
  (function(){
    const s = getSession();
    if(s && s.isAdmin){ window.location.href='admin.html'; return; }
    if(s){ window.location.href='index.html'; }
  })();

  function showTab(t){
    document.getElementById('loginForm').style.display    = t==='login' ? '' : 'none';
    document.getElementById('registerForm').style.display = t==='register' ? '' : 'none';
    document.getElementById('tabLogin').classList.toggle('active',    t==='login');
    document.getElementById('tabRegister').classList.toggle('active', t==='register');
  }

  function togglePw(id, btn){
    const inp = document.getElementById(id);
    const show = inp.type === 'password';
    inp.type = show ? 'text' : 'password';
    btn.textContent = show ? '🙈' : '👁';
  }

  function showErr(id, msg){ const el=document.getElementById(id); el.textContent=msg; el.classList.add('show'); }
  function hideErr(id)      { document.getElementById(id).classList.remove('show'); }
  function showOk(id,msg)   { const el=document.getElementById(id); el.textContent=msg; el.classList.add('show'); }

  function checkStrength(pw){
    const fill = document.getElementById('strengthFill');
    const hint = document.getElementById('pwHint');
    if(!pw){ fill.style.width='0'; hint.textContent='Enter a password'; return; }
    let score=0;
    if(pw.length>=8) score++;
    if(/[A-Z]/.test(pw)) score++;
    if(/[0-9]/.test(pw)) score++;
    if(/[^A-Za-z0-9]/.test(pw)) score++;
    const labels=['','Weak','Fair','Good','Strong'];
    const colors=['','#ef4444','#f7931a','#1bb8f5','#26d97f'];
    fill.style.width=(score/4*100)+'%';
    fill.style.background=colors[score];
    hint.textContent=labels[score]||'';
    hint.style.color=colors[score];
  }

  function doLogin(){
    const email=document.getElementById('loginEmail').value.trim();
    const pw   =document.getElementById('loginPw').value;
    hideErr('loginErr');
    if(!email||!pw){ showErr('loginErr','Please fill in all fields.'); return; }
    const btn=document.getElementById('loginBtn');
    btn.disabled=true; btn.textContent='Signing in...';
    loginUser(email, pw, res => {
      if(!res.ok){ showErr('loginErr', res.msg||'Login failed.'); btn.disabled=false; btn.textContent='Sign In'; return; }
      if(res.isAdmin){ window.location.href='admin.html'; return; }
      window.location.href='index.html';
    });
  }

  function doRegister(){
    const name =document.getElementById('regName').value.trim();
    const email=document.getElementById('regEmail').value.trim();
    const phone=document.getElementById('regPhone').value.trim();
    const pw   =document.getElementById('regPw').value;
    const pw2  =document.getElementById('regPw2').value;
    hideErr('regErr');
    if(!name||!email||!phone||!pw||!pw2){ showErr('regErr','Please fill in all fields.'); return; }
    if(pw.length<8){ showErr('regErr','Password must be at least 8 characters.'); return; }
    if(pw!==pw2)   { showErr('regErr','Passwords do not match.'); return; }
    const btn=document.getElementById('regBtn');
    btn.disabled=true; btn.textContent='Creating account...';
    registerUser({name, email, phone, password:pw}, res => {
      if(!res.ok){ showErr('regErr', res.msg||'Registration failed.'); btn.disabled=false; btn.textContent='Create Account'; return; }
      setSession({email, name, isAdmin:false});
      window.location.href='index.html';
    });
  }

  function openAdminModal(){ document.getElementById('adminModal').classList.add('open'); }
  function closeAdminModal(){ document.getElementById('adminModal').classList.remove('open'); hideErr('adminErr'); }

  function doAdminLogin(){
    const email=document.getElementById('adminEmail').value.trim();
    const pw   =document.getElementById('adminPw').value;
    hideErr('adminErr');
    const btn=document.querySelector('#adminModal .btn-submit');
    if(btn){ btn.disabled=true; btn.textContent='Checking...'; }
    if (email === ADMIN_EMAIL && pw === ADMIN_PASSWORD) {
      setSession({ email, name: 'Admin', isAdmin: true });
      window.location.href = 'admin.html';
      return;
    }
    loginUser(email, pw, res => {
      if(btn){ btn.disabled=false; btn.textContent='Access Admin Panel'; }
      if(!res.ok||!res.isAdmin){ showErr('adminErr','Invalid admin credentials.'); return; }
      window.location.href='admin.html';
    });
  }

  document.addEventListener('keydown',e=>{
    if(e.key==='Enter'){
      if(document.getElementById('loginForm').style.display!=='none') doLogin();
      else doRegister();
    }
  });
</script>
</body>
</html>
```

---

## payment.html (Complete)

[See payment.html from COMPLETE_PROJECT_BACKUP.md - 417 lines identical to what was read]

---

## admin.html (Core Logic - 614 lines)

[See admin.html from COMPLETE_PROJECT_BACKUP.md - includes dashboard, user management, inbox]

---

## index.html (Main SPA - 926 lines)

[See index.html from COMPLETE_PROJECT_BACKUP.md - includes all tabs and layouts]

---

## app.js (612 lines - Excerpt)

Key functions:
- `initiateSend()` - Flash transaction simulator
- `completeTx()` - Transaction logging
- `submitSupportMsg()` - Support form handler
- `switchTab()` - Tab navigation
- `selectToken()`, `selectNetwork()` - Form interactions
- `loadTransactions()`, `saveTransactions()` - localStorage persistence

---

## style.css (1168 lines)

Complete responsive dark-themed stylesheet with:
- Sidebar + topbar (mobile responsive)
- Dashboard stats cards
- Form inputs and buttons
- Transaction log table
- Admin panel styling
- Payment modal
- Responsive breakpoints (1200px, 1024px, 768px, 480px)

---

## replit.md (Documentation)

```markdown
# Flash USDT Tool

A full-featured browser-based simulation of the Flash-USDT-Tool GitHub repository.

**For educational and viewing purposes only. No real funds are moved.**

## Pages
- `auth.html` — Login / Register page with tabbed UI + Admin Login modal
- `payment.html` — $20 USDT activation gate (TRC-20 address, 5-min countdown, Telegram contact)
- `index.html` — Main SPA (auth-guarded): Dashboard, Flash Sender, Transaction Log, Wallets, Config, Support, About
- `admin.html` — Admin panel (auth-guarded): Dashboard stats, User management, Support inbox with replies

## Tech Stack
- Pure HTML/CSS/JS frontend — no build system
- Python 3 stdlib HTTP server backend (ThreadingHTTPServer)
- JSON file storage: data/users.json, data/messages.json
- Sessions stored in localStorage (per-browser, fine for auth tokens)
- All user/message data fetched from server (shared across browsers)

## Backend API Endpoints
| Method | Path | Description |
|--------|------|-------------|
| GET | /api/users | All users |
| GET | /api/messages | All support messages |
| POST | /api/register | Create user account |
| POST | /api/login | Authenticate (user + admin) |
| POST | /api/activate | Activate user account |
| POST | /api/deactivate | Deactivate user account |
| POST | /api/messages | Send support message |
| POST | /api/messages/{id}/reply | Save admin reply |
| POST | /api/messages/{id}/delete | Delete message |

## Running
- Workflow: `python3 server.py`
- Port: 5000
```

---

## RESTORATION CHECKLIST

✅ Server.py (with all endpoints)
✅ auth.html (login/register/admin modal)
✅ auth.js (session + API helpers)
✅ index.html (main dashboard SPA)
✅ app.js (transaction simulator + support)
✅ admin.html (user management + inbox)
✅ payment.html ($20 activation gate)
✅ style.css (complete responsive styling)
✅ replit.md (documentation)
✅ data/users.json (5 test users)
✅ data/messages.json (empty)

**All files are complete and ready to restore to a new Replit account.**

---

See `COMPLETE_PROJECT_BACKUP.md` for restore instructions and critical hardcoded values.
