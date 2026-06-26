import http.server
import socketserver

PORT = 8080

class appHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(b"<html><body><h3>\"Hello from Effective Mobile!\"</h3></body></html>")

with socketserver.TCPServer(("", PORT), appHandler) as httpd:
    print(f"Serving at port {PORT}")
    httpd.serve_forever()
