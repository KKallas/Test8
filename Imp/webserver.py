"""Simple Python 3 webserver using only the standard library.

Usage:
    python3 webserver.py [--port PORT]

Defaults to port 8000. Visit http://localhost:8000 in a browser.
"""

import argparse
import logging
from http.server import BaseHTTPRequestHandler, HTTPServer

# Configure basic logging for incoming requests
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)


HTML_PAGE = """<!DOCTYPE html>
<html>
  <head><title>Hello</title></head>
  <body>
    <h1>Hello, World!</h1>
    <p>Served by a simple Python 3 webserver.</p>
  </body>
</html>
"""


class HelloHandler(BaseHTTPRequestHandler):
    """Handle GET requests by returning a basic hello page."""

    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(HTML_PAGE.encode("utf-8"))
        else:
            self.send_response(404)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"Not Found")

    def log_message(self, format, *args):
        # Route default access logs through our logger
        logger.info("%s - %s", self.address_string(), format % args)


def run(port: int = 8000) -> None:
    """Start the webserver on the given port."""
    server_address = ("", port)
    httpd = HTTPServer(server_address, HelloHandler)
    logger.info("Starting webserver on http://localhost:%d", port)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        logger.info("Shutting down webserver")
        httpd.server_close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Simple Python 3 webserver")
    parser.add_argument(
        "--port",
        type=int,
        default=8000,
        help="Port to listen on (default: 8000)",
    )
    args = parser.parse_args()
    run(args.port)


if __name__ == "__main__":
    main()
