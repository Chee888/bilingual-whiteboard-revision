"""Tiny static server so the self-contained player can be opened in a live browser
preview. Serves the project dir on 0.0.0.0:8000 and redirects / to the player."""
import http.server


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("", "/"):
            self.path = "/whiteboard_landscape.html"
        return super().do_GET()

    def end_headers(self):
        # The player is one big inline file; never let a proxy cache a stale copy.
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


class Server(http.server.ThreadingHTTPServer):
    allow_reuse_address = True
    daemon_threads = True   # a client that resets mid-download must not wedge the preview


with Server(("0.0.0.0", 8000), Handler) as httpd:
    httpd.serve_forever()
