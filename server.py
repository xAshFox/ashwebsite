import http.server
import socketserver
import webbrowser

PORT = 8000
Handler = http.server.SimpleHTTPRequestHandler

class NoCacheHTTPRequestHandler(Handler):
    def end_headers(self):
        # Disable caching for smooth real-time web development
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate, max-age=0')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

def start_server():
    try:
        with socketserver.TCPServer(("", PORT), NoCacheHTTPRequestHandler) as httpd:
            print("\n" + "=" * 52)
            print("  HashBambo Community Web Server Started Successfully!")
            print(f"  Access local site at: http://localhost:{PORT}")
            print("=" * 52)
            print("  Press Ctrl+C inside the terminal to stop hosting.")
            
            # Automatically launch default browser to display the site
            try:
                webbrowser.open(f"http://localhost:{PORT}")
            except Exception as e:
                print(f"  Could not auto-open browser: {e}")
                
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n  Shutting down HashBambo Web Server. Goodbye!")
    except OSError as e:
        print(f"\n  Error starting server: {e}")
        print(f"  Port {PORT} might already be in use. Try closing another process or change PORT in server.py.")

if __name__ == "__main__":
    start_server()
