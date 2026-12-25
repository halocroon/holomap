import json, os, socket, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

FILE = "scan.jsonl"
pos, scan, points, seen = None, False, [], set()

def add(p):
    key = tuple(v // 2 for v in p)  # одна точка на кубик 2 м
    if key in seen:
        return False
    seen.add(key)
    points.append(p)
    return True

if os.path.exists(FILE):
    with open(FILE) as f:
        for line in f:
            add(json.loads(line))

def from_game():
    global pos
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind(("127.0.0.1", 5005))
    while True:
        try:
            raw, addr = s.recvfrom(65535)
            d = json.loads(raw)
            flat = d.pop("p", [])
            pos = d
            with open(FILE, "a") as f:
                for i in range(0, len(flat), 3):
                    p = flat[i:i + 3]
                    if add(p):
                        f.write(json.dumps(p) + "\n")
            s.sendto(b"1" if scan else b"0", addr)
        except (OSError, ValueError) as e:
            print(e)

class Handler(SimpleHTTPRequestHandler):
    def send(self, data):
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def do_GET(self):
        global scan
        if self.path == "/pos":
            self.send(pos)
        elif self.path == "/scan":
            scan = not scan
            self.send(scan)
        elif self.path.startswith("/points?"):
            start = int(self.path.split("=")[1])
            self.send(points[start:start + 20000])
        else:
            super().do_GET()

    def log_message(self, *args):
        pass

threading.Thread(target=from_game, daemon=True).start()
print("Открой http://localhost:8000/holo.html")
ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()