
from http.server import HTTPServer, BaseHTTPRequestHandler

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        html = """
        <html>
        <head><title>Intern Assessment</title></head>
        <body>
            <h1>Intern Assessment — Haribabu</h1>
            <p>Python application running inside Docker!</p>
        </body>
        </html>
        """
        self.wfile.write(html.encode())

server = HTTPServer(("0.0.0.0", 8080), MyHandler)
print("Server running on port 8080")
server.serve_forever()

