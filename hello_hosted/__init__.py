"""HTTP request handler package for serving local web requests."""

from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs


class HelloHosted(BaseHTTPRequestHandler):
    """Handles incoming HTTP requests for the application."""

    def do_GET(self):
        """Handles incoming GET requests"""
        q = parse_qs(urlparse(self.path).query).get("q", [None])[0]
        body = f"Hello {q}" if q else "Hello world"
        data = body.encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8000), HelloHosted).serve_forever()
