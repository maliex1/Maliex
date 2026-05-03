# Flash USDT Tool

## Overview
A full-featured browser-based simulation of the Flash-USDT-Tool GitHub repository.
Flash USDT Sender — Multi-network flash transaction tool for USDT, BTC, and ETH with user auth, payment gate, admin panel, and support inbox.

**For educational and viewing purposes only. No real funds are moved.**

## Pages
- `auth.html` — Login / Register page with tabbed UI + Admin Login modal
- `payment.html` — $20 USDT activation gate (TRC-20 address, 5-min countdown, Telegram contact)
- `index.html` — Main SPA (auth-guarded): Dashboard, Flash Sender, Transaction Log, Wallets, Config, Support, About
- `admin.html` — Admin panel (auth-guarded): Dashboard stats, User management, Support inbox with replies

## App Tabs (index.html)
- **Dashboard** — Stats, quick-send, recent activity, live network status
- **Flash Sender** — Full transaction form: token, network, address, amount, duration, gas, confirmations
- **Transaction Log** — History with filtering
- **Wallets** — Supported wallet compatibility guide
- **Config** — RPC nodes, API keys, settings, config.json exporter
- **Support** — Contact form → admin inbox, Telegram link (@montesino0)
- **About** — Repo listing, features, tags, disclaimer

## Admin Panel (admin.html)
- Dashboard: total users, activated, pending, unread messages
- User management: search, activate/deactivate, full table
- Support inbox: read messages, write & save replies, delete messages
- Admin credentials: `admin@gmail.com` / `7041956191`

## Auth Flow
1. Visit any page → redirected to `auth.html` if no valid session (auth guard in app.js, payment.html, admin.html)
2. Register → POST /api/register → account created in shared data/users.json
3. Pay $20 USDT to TRC-20 address `TTtTNtmowK7N6f824NJeAWyU5Qc1k6uwBw`
4. Admin activates account via admin panel → POST /api/activate
5. payment.html polls /api/users every 10s — auto-shows "Activated" screen when admin flips the flag
6. Non-activated users → clicking Initialize or quickSend → redirected to payment.html
7. Dashboard shows live activation status banner (polls every 15s)

## Backend (server.py)
Python stdlib `ThreadingHTTPServer` — no external dependencies required.

### API Endpoints
| Method | Path | Description |
|--------|------|-------------|
| GET | /api/users | All users (passwords stripped) |
| GET | /api/messages | All support messages |
| POST | /api/register | Create user account |
| POST | /api/login | Authenticate (user + admin) |
| POST | /api/activate | Activate user account |
| POST | /api/deactivate | Deactivate user account |
| POST | /api/messages | Send support message |
| POST | /api/messages/{id}/reply | Save admin reply |
| POST | /api/messages/{id}/delete | Delete message |

### Data Persistence
- `data/users.json` — user accounts (shared across all browsers)
- `data/messages.json` — support inbox messages

## Files
- `server.py` — Python HTTP server: static file serving + JSON API backend
- `index.html` — Main SPA (auth-guarded)
- `auth.html` — Login/Register page
- `payment.html` — Payment gate (polls server for activation status)
- `admin.html` — Admin panel
- `auth.js` — Auth utilities: API fetch wrappers, session (localStorage), initAuthData()
- `style.css` — Complete dark-themed crypto styles (responsive)
- `app.js` — SPA interactivity + support form handler

## Tech Stack
- Pure HTML/CSS/JS frontend — no build system
- Python 3 stdlib HTTP server backend (ThreadingHTTPServer)
- JSON file storage: data/users.json, data/messages.json
- Sessions stored in localStorage (per-browser, fine for auth tokens)
- All user/message data fetched from server (shared across browsers)
- Google Fonts: Inter + JetBrains Mono

## Running
- Workflow: `python3 server.py`
- Port: 5000

## Payment Details
- Amount: $20 USDT
- Network: TRC-20 (Tron)
- Address: `TTtTNtmowK7N6f824NJeAWyU5Qc1k6uwBw`
- Telegram support: @montesino0 → https://t.me/montesino0
