#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ipad_web_terminal.py -- iPad Safari-Compatible Authenticated Web Terminal (ttyd + Cookie Auth Proxy).

Why the Cookie Proxy?
  iPad Safari drops HTTP Basic Auth headers on WebSocket upgrades (`ws://.../ws`),
  which makes raw `ttyd -c user:pass` show "Press Enter to Reconnect" on iPadOS.
  This engine binds `ttyd` strictly to loopback (`-i lo`) with an internal secret
  and serves a clean dark-mode Cookie-authenticated HTTP/WebSocket proxy on `0.0.0.0:7681`.

Usage:
  python studio.py ipad [start|status|stop|restart] [--port 7681] [--fg] [--reset] [--pass PASS]
"""
from __future__ import annotations

import argparse
import asyncio
import base64
import hashlib
import hmac
import html
import http.client
import os
import re
import secrets
import shutil
import signal
import socket
import subprocess
import sys
import time
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CRED_FILE = Path.home() / ".satyanarayan_ipad_cred"
PID_FILE = Path.home() / ".satyanarayan_ipad_ttyd.pid"
LOG_FILE = Path(os.environ.get("TMPDIR", "/data/user/0/com.termux/files/usr/tmp")) / "satyanarayan_ipad_ttyd.log"
COOKIE_NAME = "satya_ipad_session"
SESSION_TTL = 30 * 24 * 3600  # 30 days


def get_local_ips() -> list[str]:
    ips: list[str] = []
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            if ip and not ip.startswith("127."):
                ips.append(ip)
    except Exception:
        pass
    ifconfig = shutil.which("ifconfig")
    if ifconfig:
        try:
            out = subprocess.check_output([ifconfig], text=True, stderr=subprocess.DEVNULL, timeout=5)
            for m in re.findall(r"inet\s+(?:addr:)?(\d+\.\d+\.\d+\.\d+)", out):
                if not m.startswith("127.") and m not in ips:
                    ips.append(m)
        except Exception:
            pass
    return ips


def load_or_create_cred(reset: bool = False, custom_pass: str | None = None) -> str:
    if custom_pass:
        cred = f"satya:{custom_pass}"
        CRED_FILE.write_text(cred + "\n", encoding="utf-8")
        os.chmod(CRED_FILE, 0o600)
        return cred
    env_cred = os.environ.get("IPAD_TERM_CRED", "").strip()
    if env_cred and ":" in env_cred and not reset:
        return env_cred
    if CRED_FILE.exists() and not reset:
        existing = CRED_FILE.read_text(encoding="utf-8", errors="replace").strip()
        if ":" in existing:
            return existing
    token = secrets.token_urlsafe(6).replace("-", "a").replace("_", "9")
    cred = f"satya:{token}"
    CRED_FILE.write_text(cred + "\n", encoding="utf-8")
    os.chmod(CRED_FILE, 0o600)
    return cred


def is_running() -> int | None:
    if not PID_FILE.exists():
        return None
    try:
        pid = int(PID_FILE.read_text().strip())
        os.kill(pid, 0)
        return pid
    except Exception:
        try:
            PID_FILE.unlink()
        except OSError:
            pass
        return None


def stop_server() -> bool:
    pid = is_running()
    stopped = False
    if pid is not None:
        try:
            # Kill entire process group so both proxy and child ttyd exit cleanly
            try:
                pgid = os.getpgid(pid)
                os.killpg(pgid, signal.SIGTERM)
            except Exception:
                os.kill(pid, signal.SIGTERM)
            for _ in range(20):
                time.sleep(0.1)
                try:
                    os.kill(pid, 0)
                except ProcessLookupError:
                    break
            stopped = True
        except Exception:
            pass
    # Also clean up any leftover ttyd bound to loopback from earlier sessions
    pkill = shutil.which("pkill")
    if pkill:
        subprocess.run([pkill, "-f", "ttyd.*-i lo"], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
    try:
        PID_FILE.unlink()
    except OSError:
        pass
    return stopped


def print_connection_info(port: int, cred: str) -> None:
    user, pw = cred.split(":", 1)
    ips = get_local_ips()
    print("=" * 64)
    print("📱 IPAD SAFARI WEB TERMINAL READY")
    print("=" * 64)
    if ips:
        for ip in ips:
            print(f"  🌐 Safari URL : http://{ip}:{port}")
    else:
        print(f"  🌐 Safari URL : http://<phone-wifi-ip>:{port}")
    print(f"  👤 Username   : {user}")
    print(f"  🔑 Password   : {pw}")
    print(f"  📂 Directory  : {ROOT}")
    print("  💡 iPad Tip   : Safari -> Share -> 'Add to Home Screen'")
    print("=" * 64)


def _login_html(user: str, error_msg: str = "") -> bytes:
    err_block = f'<p class="err">{html.escape(error_msg)}</p>' if error_msg else ""
    body = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,viewport-fit=cover">
<title>Satyanarayan Studio — iPad Terminal</title>
<style>
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; min-height: 100vh; display: flex; align-items: center; justify-content: center;
          background: #0d1117; color: #e6edf3; font-family: -apple-system, system-ui, sans-serif; padding: 20px; }}
  .card {{ width: 100%; max-width: 390px; background: #161b22; border: 1px solid #30363d;
           border-radius: 16px; padding: 28px 24px; box-shadow: 0 12px 32px rgba(0,0,0,0.45); }}
  h1 {{ margin: 0 0 6px; font-size: 1.35rem; color: #7ee787; }}
  p.sub {{ margin: 0 0 20px; font-size: 0.9rem; color: #8b949e; }}
  label {{ display: block; font-size: 0.85rem; margin-bottom: 6px; color: #c9d1d9; }}
  input {{ width: 100%; padding: 13px 14px; border-radius: 10px; border: 1px solid #30363d;
           background: #0d1117; color: #fff; font-size: 1rem; margin-bottom: 14px; outline: none; }}
  input:focus {{ border-color: #58a6ff; }}
  button {{ width: 100%; padding: 14px; border: 0; border-radius: 10px; background: #238636;
            color: #fff; font-size: 1.05rem; font-weight: 600; cursor: pointer; }}
  button:active {{ background: #2ea043; }}
  .err {{ background: rgba(248,81,73,0.15); border: 1px solid #f85149; color: #ffa198;
          padding: 10px 12px; border-radius: 8px; font-size: 0.9rem; margin-bottom: 14px; }}
</style>
</head>
<body>
<form class="card" method="POST" action="/_login">
  <h1>Satyanarayan Studio</h1>
  <p class="sub">iPad Safari Terminal Login</p>
  {err_block}
  <label for="u">Username</label>
  <input id="u" name="username" value="{html.escape(user)}" autocomplete="username" autocapitalize="none" required>
  <label for="p">Password</label>
  <input id="p" name="password" type="password" autocomplete="current-password" autofocus required>
  <button type="submit">Open Terminal</button>
</form>
</body>
</html>"""
    return body.encode("utf-8")


class CookieAuthProxy:
    def __init__(self, listen_port: int, upstream_port: int, public_cred: str, inner_cred: str):
        self.listen_port = listen_port
        self.upstream_port = upstream_port
        self.expected_user, self.expected_pass = public_cred.split(":", 1)
        self.inner_auth_b64 = base64.b64encode(inner_cred.encode("utf-8")).decode("ascii")
        self.signing_key = secrets.token_bytes(32)

    def _sign_cookie(self, user: str) -> str:
        exp = int(time.time()) + SESSION_TTL
        payload = f"{user}|{exp}"
        sig = hmac.new(self.signing_key, payload.encode("utf-8"), hashlib.sha256).hexdigest()
        return f"{payload}|{sig}"

    def _verify_cookie(self, raw_cookie_hdr: str) -> bool:
        if not raw_cookie_hdr:
            return False
        for part in raw_cookie_hdr.split(";"):
            part = part.strip()
            if not part.startswith(COOKIE_NAME + "="):
                continue
            val = part.split("=", 1)[1].strip()
            fields = val.split("|")
            if len(fields) != 3:
                continue
            user, exp_s, sig = fields
            if not exp_s.isdigit() or int(exp_s) < int(time.time()):
                continue
            expected_sig = hmac.new(self.signing_key, f"{user}|{exp_s}".encode("utf-8"), hashlib.sha256).hexdigest()
            if hmac.compare_digest(sig, expected_sig) and hmac.compare_digest(user, self.expected_user):
                return True
        return False

    def _check_basic_auth(self, auth_hdr: str) -> bool:
        if not auth_hdr.lower().startswith("basic "):
            return False
        try:
            decoded = base64.b64decode(auth_hdr.split(" ", 1)[1].strip()).decode("utf-8")
            u, p = decoded.split(":", 1)
            return hmac.compare_digest(u, self.expected_user) and hmac.compare_digest(p, self.expected_pass)
        except Exception:
            return False

    @staticmethod
    async def _pipe(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        try:
            while True:
                data = await reader.read(65536)
                if not data:
                    break
                writer.write(data)
                await writer.drain()
        except Exception:
            pass
        finally:
            try:
                writer.close()
            except Exception:
                pass

    async def handle_client(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        up_writer: asyncio.StreamWriter | None = None
        try:
            raw_head = await asyncio.wait_for(reader.readuntil(b"\r\n\r\n"), timeout=15)
        except Exception:
            writer.close()
            return

        head_text = raw_head.decode("latin-1", errors="replace")
        lines = head_text.split("\r\n")
        if not lines or " " not in lines[0]:
            writer.close()
            return

        req_line = lines[0]
        parts = req_line.split(" ", 2)
        method = parts[0].upper()
        target = parts[1] if len(parts) > 1 else "/"

        headers: list[tuple[str, str]] = []
        hdr_map: dict[str, str] = {}
        for ln in lines[1:]:
            if ":" in ln:
                k, v = ln.split(":", 1)
                headers.append((k.strip(), v.strip()))
                hdr_map[k.strip().lower()] = v.strip()

        content_len = int(hdr_map["content-length"]) if hdr_map.get("content-length", "").isdigit() else 0
        body = b""
        if content_len > 0:
            if content_len > 2 * 1024 * 1024:
                writer.close()
                return
            try:
                body = await asyncio.wait_for(reader.readexactly(content_len), timeout=15)
            except Exception:
                writer.close()
                return

        if method == "POST" and target.split("?")[0] == "/_login":
            form = urllib.parse.parse_qs(body.decode("utf-8", errors="replace"))
            u = (form.get("username") or [""])[0]
            p = (form.get("password") or [""])[0]
            if hmac.compare_digest(u, self.expected_user) and hmac.compare_digest(p, self.expected_pass):
                token = self._sign_cookie(u)
                resp = (
                    f"HTTP/1.1 303 See Other\r\n"
                    f"Location: /\r\n"
                    f"Set-Cookie: {COOKIE_NAME}={token}; Path=/; Max-Age={SESSION_TTL}; HttpOnly; SameSite=Lax\r\n"
                    f"Content-Length: 0\r\n"
                    f"Connection: close\r\n\r\n"
                ).encode("ascii")
                writer.write(resp)
                await writer.drain()
                writer.close()
                return
            html_bytes = _login_html(self.expected_user, "Wrong username or password")
            resp = (
                f"HTTP/1.1 401 Unauthorized\r\n"
                f"Content-Type: text/html; charset=utf-8\r\n"
                f"Content-Length: {len(html_bytes)}\r\n"
                f"Cache-Control: no-store\r\n"
                f"Connection: close\r\n\r\n"
            ).encode("ascii") + html_bytes
            writer.write(resp)
            await writer.drain()
            writer.close()
            return

        is_ws = "websocket" in hdr_map.get("upgrade", "").lower()
        cookie_ok = self._verify_cookie(hdr_map.get("cookie", ""))
        basic_ok = self._check_basic_auth(hdr_map.get("authorization", ""))

        if not cookie_ok:
            if is_ws and basic_ok:
                pass
            elif is_ws:
                print(f"[iPadProxy] Denied unauthenticated WS {target}", flush=True)
                writer.write(b"HTTP/1.1 401 Unauthorized\r\nContent-Length: 0\r\nConnection: close\r\n\r\n")
                await writer.drain()
                writer.close()
                return
            elif basic_ok:
                # Auto-upgrade cached Basic Auth into persistent Cookie + clean reload
                token = self._sign_cookie(self.expected_user)
                resp = (
                    f"HTTP/1.1 303 See Other\r\n"
                    f"Location: {target or '/'}\r\n"
                    f"Set-Cookie: {COOKIE_NAME}={token}; Path=/; Max-Age={SESSION_TTL}; HttpOnly; SameSite=Lax\r\n"
                    f"Cache-Control: no-store\r\n"
                    f"Content-Length: 0\r\n"
                    f"Connection: close\r\n\r\n"
                ).encode("ascii")
                writer.write(resp)
                await writer.drain()
                writer.close()
                return
            else:
                html_bytes = _login_html(self.expected_user)
                resp = (
                    f"HTTP/1.1 200 OK\r\n"
                    f"Content-Type: text/html; charset=utf-8\r\n"
                    f"Content-Length: {len(html_bytes)}\r\n"
                    f"Cache-Control: no-store\r\n"
                    f"Connection: close\r\n\r\n"
                ).encode("ascii") + html_bytes
                writer.write(resp)
                await writer.drain()
                writer.close()
                return

        if not is_ws:
            def _fetch_http():
                conn = http.client.HTTPConnection("127.0.0.1", self.upstream_port, timeout=15)
                fwd_hdrs = {
                    k: v for k, v in headers
                    if k.lower() not in ("authorization", "host", "connection", "content-length")
                }
                fwd_hdrs["Host"] = f"127.0.0.1:{self.upstream_port}"
                fwd_hdrs["Authorization"] = f"Basic {self.inner_auth_b64}"
                fwd_hdrs["Connection"] = "close"
                conn.request(method, target, body=body if body else None, headers=fwd_hdrs)
                res = conn.getresponse()
                raw_body = res.read()
                res_hdrs = res.getheaders()
                status_line = f"HTTP/1.1 {res.status} {res.reason}"
                conn.close()
                return status_line, res_hdrs, raw_body

            try:
                status_line, res_hdrs, raw_body = await asyncio.to_thread(_fetch_http)
            except Exception as e:
                print(f"[iPadProxy] HTTP upstream error {target}: {e}", flush=True)
                writer.write(b"HTTP/1.1 502 Bad Gateway\r\nContent-Length: 11\r\nConnection: close\r\n\r\nBad Gateway")
                await writer.drain()
                writer.close()
                return

            out_h = [status_line]
            for k, v in res_hdrs:
                kl = k.lower()
                if kl in ("connection", "transfer-encoding", "content-length", "cache-control"):
                    continue
                out_h.append(f"{k}: {v}")
            out_h.append(f"Content-Length: {len(raw_body)}")
            out_h.append("Cache-Control: no-store")
            out_h.append("Connection: close")
            writer.write(("\r\n".join(out_h) + "\r\n\r\n").encode("latin-1") + raw_body)
            await writer.drain()
            writer.close()
            return

        # Authenticated WebSocket -> forward cleanly to loopback ttyd with internal Basic Auth
        try:
            up_reader, up_writer = await asyncio.open_connection("127.0.0.1", self.upstream_port)
        except Exception as e:
            print(f"[iPadProxy] WS upstream error: {e}", flush=True)
            writer.write(b"HTTP/1.1 502 Bad Gateway\r\nContent-Length: 11\r\nConnection: close\r\n\r\nBad Gateway")
            await writer.drain()
            writer.close()
            return

        out_lines = [req_line]
        for k, v in headers:
            kl = k.lower()
            if kl in ("authorization", "host"):
                continue
            out_lines.append(f"{k}: {v}")
        out_lines.append(f"Host: 127.0.0.1:{self.upstream_port}")
        out_lines.append(f"Authorization: Basic {self.inner_auth_b64}")
        forwarded = ("\r\n".join(out_lines) + "\r\n\r\n").encode("latin-1") + body

        up_writer.write(forwarded)
        await up_writer.drain()

        await asyncio.gather(
            self._pipe(reader, up_writer),
            self._pipe(up_reader, writer),
        )


def _run_proxy_and_ttyd(port: int, cred: str) -> int:
    ttyd_bin = shutil.which("ttyd")
    bash_bin = shutil.which("bash") or "/data/user/0/com.termux/files/usr/bin/bash"
    if not ttyd_bin:
        print("❌ 'ttyd' is not installed. Run: pkg install -y ttyd", file=sys.stderr)
        return 1

    inner_port = port + 10000 if port < 55000 else port - 10000
    inner_cred = f"internal:{secrets.token_hex(16)}"

    ttyd_cmd = [
        ttyd_bin,
        "-W",
        "-i", "lo",
        "-p", str(inner_port),
        "-c", inner_cred,
        "-w", str(ROOT),
        "-t", "fontSize=15",
        "-t", "cursorBlink=true",
        bash_bin, "-l",
    ]
    ttyd_proc = subprocess.Popen(
        ttyd_cmd,
        stdin=subprocess.DEVNULL,
        stdout=sys.stdout,
        stderr=sys.stderr,
    )

    def _cleanup(*_):
        if ttyd_proc.poll() is None:
            ttyd_proc.terminate()
            try:
                ttyd_proc.wait(timeout=3)
            except Exception:
                ttyd_proc.kill()
        raise SystemExit(0)

    signal.signal(signal.SIGTERM, _cleanup)
    signal.signal(signal.SIGINT, _cleanup)

    # Wait briefly for loopback ttyd readiness
    for _ in range(30):
        if ttyd_proc.poll() is not None:
            print("❌ Inner ttyd exited unexpectedly.", file=sys.stderr)
            return 1
        try:
            with socket.create_connection(("127.0.0.1", inner_port), timeout=0.5):
                break
        except OSError:
            time.sleep(0.1)

    proxy = CookieAuthProxy(port, inner_port, cred, inner_cred)

    async def _serve():
        server = await asyncio.start_server(proxy.handle_client, "0.0.0.0", port)
        async with server:
            await server.serve_forever()

    try:
        asyncio.run(_serve())
    finally:
        if ttyd_proc.poll() is None:
            ttyd_proc.terminate()
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Start iPad Safari-compatible Web Terminal (ttyd + Cookie Auth)")
    ap.add_argument("action", nargs="?", default="start", choices=["start", "stop", "status", "restart"])
    ap.add_argument("--port", type=int, default=7681, help="HTTP port (default: 7681)")
    ap.add_argument("--fg", action="store_true", help="Run in foreground instead of background")
    ap.add_argument("--reset", action="store_true", help="Generate a fresh random login password")
    ap.add_argument("--pass", dest="custom_pass", help="Set a custom login password")
    ap.add_argument("--_worker", action="store_true", help=argparse.SUPPRESS)
    args = ap.parse_args(argv)

    if args._worker:
        cred = load_or_create_cred()
        return _run_proxy_and_ttyd(args.port, cred)

    if args.action == "stop":
        stopped = stop_server()
        print("🛑 Stopped iPad Web Terminal." if stopped else "ℹ️ iPad Web Terminal was not running.")
        return 0

    if args.action == "status":
        pid = is_running()
        if pid:
            cred = load_or_create_cred()
            print(f"✅ Running (PID {pid})")
            print_connection_info(args.port, cred)
        else:
            print("ℹ️ iPad Web Terminal is not running. Start with: python3 studio.py ipad start")
        return 0

    if not shutil.which("ttyd"):
        print("❌ 'ttyd' is not installed. Run: pkg install -y ttyd", file=sys.stderr)
        return 1

    if args.action == "restart" or args.reset or args.custom_pass:
        stop_server()
    elif is_running():
        # Replace older bare ttyd instances cleanly on restart-style re-invocation if needed
        pass

    existing_pid = is_running()
    cred = load_or_create_cred(reset=args.reset, custom_pass=args.custom_pass)

    if existing_pid and not args.fg:
        print(f"ℹ️ Already running (PID {existing_pid})")
        print_connection_info(args.port, cred)
        return 0

    if args.fg:
        print_connection_info(args.port, cred)
        return _run_proxy_and_ttyd(args.port, cred)

    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    worker_cmd = [sys.executable, __file__, "start", "--port", str(args.port), "--_worker"]
    with open(LOG_FILE, "wb") as log_f:
        proc = subprocess.Popen(
            worker_cmd,
            stdin=subprocess.DEVNULL,
            stdout=log_f,
            stderr=log_f,
            start_new_session=True,
        )

    for _ in range(30):
        if proc.poll() is not None:
            print("❌ Failed to start iPad Web Terminal. Check log:", LOG_FILE, file=sys.stderr)
            return 1
        try:
            with socket.create_connection(("127.0.0.1", args.port), timeout=0.5):
                break
        except OSError:
            time.sleep(0.1)

    PID_FILE.write_text(str(proc.pid), encoding="utf-8")
    print(f"✅ Started in background (PID {proc.pid})")
    print_connection_info(args.port, cred)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
