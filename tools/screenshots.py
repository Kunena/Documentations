"""
Retake the screenshots of the documentation.

    python tools/screenshots.py [--site https://localhost/tests] [--only <part of a path>] [--dry-run]

Reads tools/screenshots.json and, for every shot, opens the page of the test site in headless Chrome with an empty
profile (a guest, no cookies), hides the Joomla debug bar and the selectors given, and saves a capture of the element
(by default #kunena, the forum without the site template) over the image in the documentation.

Use a test site with test data only: the images are published. Needs Google Chrome (or set CHROME to its path) and
Python 3.10+, nothing else. After a run, look at the changed images (git diff --stat) before committing them.
"""
import argparse
import base64
import json
import os
import socket
import struct
import subprocess
import sys
import tempfile
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = os.environ.get("CHROME") or next(
    (p for p in [r"C:\Program Files\Google\Chrome\Application\chrome.exe", "/usr/bin/google-chrome",
                 "/usr/bin/chromium", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"] if os.path.exists(p)),
    "chrome")
def _free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


PORT = _free_port()


class WebSocket:
    def __init__(self, url):
        host_port, path = url[len("ws://"):].split("/", 1)
        host, port = host_port.split(":")
        self.sock = socket.create_connection((host, int(port)), timeout=30)
        key = base64.b64encode(os.urandom(16)).decode()
        self.sock.sendall((f"GET /{path} HTTP/1.1\r\nHost: {host_port}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
                           f"Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n").encode())
        response = b""
        while b"\r\n\r\n" not in response:
            response += self.sock.recv(4096)
        if b" 101 " not in response.split(b"\r\n", 1)[0]:
            raise RuntimeError("No WebSocket: " + response.decode(errors="replace"))
        self.buffer = response.split(b"\r\n\r\n", 1)[1]
        self.next_id = 0

    def _read(self, n):
        while len(self.buffer) < n:
            chunk = self.sock.recv(1 << 20)
            if not chunk:
                raise RuntimeError("Connection closed")
            self.buffer += chunk
        data, self.buffer = self.buffer[:n], self.buffer[n:]
        return data

    def send(self, text):
        payload = text.encode()
        header = bytes([0x81])
        mask = os.urandom(4)
        if len(payload) < 126:
            header += bytes([0x80 | len(payload)])
        elif len(payload) < 65536:
            header += bytes([0x80 | 126]) + struct.pack(">H", len(payload))
        else:
            header += bytes([0x80 | 127]) + struct.pack(">Q", len(payload))
        self.sock.sendall(header + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(payload)))

    def receive(self):
        message = b""
        while True:
            first, second = self._read(2)
            length = second & 0x7F
            if length == 126:
                length = struct.unpack(">H", self._read(2))[0]
            elif length == 127:
                length = struct.unpack(">Q", self._read(8))[0]
            message += self._read(length)
            if first & 0x80:
                return message.decode()

    def call(self, method, **params):
        self.next_id += 1
        self.send(json.dumps({"id": self.next_id, "method": method, "params": params}))
        while True:
            reply = json.loads(self.receive())
            if reply.get("id") == self.next_id:
                if "error" in reply:
                    raise RuntimeError(f"{method}: {reply['error']}")
                return reply.get("result", {})




def start_chrome():
    profile = tempfile.mkdtemp(prefix="kd-shots-")
    chrome = subprocess.Popen([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                               f"--remote-debugging-port={PORT}", f"--user-data-dir={profile}",
                               "--ignore-certificate-errors", "--no-first-run", "about:blank"],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(50):
        try:
            targets = json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json/list"))
            return chrome, WebSocket(next(t for t in targets if t["type"] == "page")["webSocketDebuggerUrl"])
        except Exception:
            time.sleep(0.2)
    chrome.kill()
    raise RuntimeError(f"Chrome did not start ({CHROME})")


def capture(ws, url, out, selector, width=1100, pad=0, hide="", js="", dark=False):
    ws.call("Emulation.setDeviceMetricsOverride", width=width, height=900, deviceScaleFactor=1, mobile=False)
    ws.call("Emulation.setEmulatedMedia",
            features=[{"name": "prefers-color-scheme", "value": "dark" if dark else "light"}])
    ws.call("Page.navigate", url=url)
    time.sleep(0.3)
    for _ in range(100):
        if ws.call("Runtime.evaluate", expression="document.readyState",
                   returnByValue=True)["result"].get("value") == "complete":
            break
        time.sleep(0.1)
    time.sleep(1.0)
    hidden = "#system-debug, .phpdebugbar" + ("," + hide if hide else "")
    script = f"""
        (async () => {{
            const style = document.createElement('style');
            style.textContent = {json.dumps(hidden)} + ' {{ display: none !important; }} *, *::before, *::after {{ transition: none !important; animation: none !important; caret-color: transparent !important; }}';
            document.head.append(style);
            {js}
            await new Promise(r => setTimeout(r, 400));
            await document.fonts.ready;
            const el = document.querySelector({json.dumps(selector)});
            if (!el) return null;
            const r = el.getBoundingClientRect();
            return {{x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height, total: document.documentElement.scrollHeight}};
        }})()
    """
    box = ws.call("Runtime.evaluate", expression=script, awaitPromise=True, returnByValue=True)["result"].get("value")
    if not box:
        raise RuntimeError(f"no element {selector}")
    ws.call("Emulation.setDeviceMetricsOverride", width=width, height=int(min(box["total"], 6000)),
            deviceScaleFactor=1, mobile=False)
    time.sleep(0.3)
    clip = {"x": max(0, box["x"] - pad), "y": max(0, box["y"] - pad), "width": box["w"] + 2 * pad,
            "height": min(box["h"] + 2 * pad, 2400), "scale": 1}
    data = base64.b64decode(ws.call("Page.captureScreenshot", format="png", clip=clip,
                                    captureBeyondViewport=True)["data"])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "wb") as f:
        f.write(data)
    return int(clip["width"]), int(clip["height"])


def main():
    parser = argparse.ArgumentParser(description="Retake the screenshots of the documentation.")
    parser.add_argument("--site", default="https://localhost/tests", help="the test site (default %(default)s)")
    parser.add_argument("--only", default="", help="only the shots whose output path contains this text")
    parser.add_argument("--dry-run", action="store_true", help="list the shots without taking them")
    args = parser.parse_args()

    with open(os.path.join(ROOT, "tools", "screenshots.json"), encoding="utf-8") as f:
        manifest = json.load(f)
    shots = [{**manifest.get("defaults", {}), **s} for s in manifest["shots"] if args.only in s["out"]]
    if args.dry_run:
        for s in shots:
            print(f"{args.site.rstrip('/')}/{s['url']} -> {s['out']}")
        return 0

    chrome, ws = start_chrome()
    failed = 0
    try:
        ws.call("Page.enable")
        for s in shots:
            out = os.path.normpath(os.path.join(ROOT, s["out"]))
            if not out.startswith(ROOT + os.sep):
                print(f"skipped {s['out']}: outside the documentation")
                failed += 1
                continue
            try:
                w, h = capture(ws, f"{args.site.rstrip('/')}/{s['url']}", out, s["selector"], s.get("width", 1100),
                               s.get("pad", 0), s.get("hide", ""), s.get("js", ""), s.get("dark", False))
                print(f"{s['out']}: {w}x{h}")
            except Exception as e:
                print(f"FAILED {s['out']}: {e}")
                failed += 1
    finally:
        chrome.terminate()
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
