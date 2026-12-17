#!/usr/bin/env python3
"""Simple HTTP server for Termux (Python 3)."""

import http.server
import socketserver
import sys
import os

PORT = 8080

class Handler(http.server.SimpleHTTPRequestHandler):
    """Serve files from the current directory."""
    def log_message(self, format, *args):
        # Suppress default logging to keep output clean
        pass


def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"Serving HTTP on 0.0.0.0 port {PORT} (http://localhost:{PORT}/)")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down server.")
            httpd.server_close()


if __name__ == "__main__":
    main()
