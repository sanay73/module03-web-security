from http.server import SimpleHTTPRequestHandler, HTTPServer

class SecureHandler(SimpleHTTPRequestHandler):

    # Hide Python version information
    server_version = "WebSecurityLab"
    sys_version = ""

    # Add security headers
    def end_headers(self):

        self.send_header(
            "Content-Security-Policy",
            "default-src 'self'; "
            "object-src 'none'; "
            "base-uri 'self'; "
            "form-action 'self'; "
            "frame-ancestors 'none'"
        )

        self.send_header("X-Frame-Options", "DENY")

        self.send_header(
            "X-Content-Type-Options",
            "nosniff"
        )

        self.send_header(
            "Referrer-Policy",
            "strict-origin-when-cross-origin"
        )

        super().end_headers()


# Start local web server
server = HTTPServer(
    ("127.0.0.1", 8000),
    SecureHandler
)

print("Secure Web Server running on port 8000")

server.serve_forever()
