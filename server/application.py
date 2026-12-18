import http.server
import socketserver

PORT = 8000


class TestMe:
    def take_five(self):
        return 5

    def port(self):
        return PORT


if __name__ == "__main__":

    
    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", PORT), handler) as http_server:
        print(f"Serving at port {PORT}")
        http_server.serve_forever()