from http.server import BaseHTTPRequestHandler
import json
from urllib.parse import urlparse, parse_qs

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        query = parse_qs(urlparse(self.path).query)

        f1 = float(query.get("f1", [0])[0])
        f2 = float(query.get("f2", [0])[0])
        f3 = float(query.get("f3", [0])[0])

        total = f1 + f2 + f3

        if total > 10:
            result = "Cyber Attack Detected"
        else:
            result = "System Safe"

        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()

        self.wfile.write(json.dumps({
            "result": result
        }).encode())