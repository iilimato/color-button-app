from http.server import HTTPServer, SimpleHTTPRequestHandler
import os

class MyHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        super().end_headers()

if __name__ == '__main__':
    port = int(os.getenv('PORT', 8080))
    server = HTTPServer(('0.0.0.0', port), MyHandler)
    print(f'Server running on port {port}...')
    print(f'Visit http://localhost:{port}')
    server.serve_forever()
