"""Render the hero brain frames with headless Chrome/Edge.

Usage: python tools/render_frames.py [N_FRAMES] [OUT_DIR]
Serves tools/brain.html on localhost, lets the page POST each canvas frame
back as PNG, then closes the browser. No third-party Python packages needed.
"""
import base64, http.server, os, subprocess, sys, threading, time, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
N = int(sys.argv[1]) if len(sys.argv) > 1 else 100
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "_frames")
os.makedirs(OUT, exist_ok=True)
state = {"got": 0, "done": False}

class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=HERE, **k)
    def log_message(self, *a):
        pass
    def do_POST(self):
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if self.path.startswith("/frame/"):
            i = int(self.path.rsplit("/", 1)[1])
            data = body.decode().split(",", 1)[1]
            with open(os.path.join(OUT, f"f{i:03d}.png"), "wb") as f:
                f.write(base64.b64decode(data))
            state["got"] += 1
        elif self.path == "/done":
            state["done"] = True
        self.send_response(200); self.end_headers(); self.wfile.write(b"ok")

srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()

cands = [r"C:\Program Files\Google\Chrome\Application\chrome.exe",
         r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"]
exe = next((c for c in cands if os.path.exists(c)), shutil.which("chrome") or shutil.which("msedge"))
prof = os.path.join(HERE, "_profile")
p = subprocess.Popen([exe, "--headless=new", "--disable-gpu", "--no-first-run",
                      f"--user-data-dir={prof}", f"http://127.0.0.1:{port}/brain.html?auto={N}"],
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
t0 = time.time()
while not state["done"] and time.time() - t0 < 600:
    time.sleep(.5)
p.terminate()
shutil.rmtree(prof, ignore_errors=True)
print(f"frames received: {state['got']}/{N} in {time.time()-t0:.0f}s ->", OUT)
