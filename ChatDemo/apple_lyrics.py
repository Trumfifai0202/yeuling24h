
import http.server
import socket
import os
import webbrowser

PORT = 8000
os.chdir(os.path.dirname(os.path.abspath(__file__)))

class Server(http.server.ThreadingHTTPServer):
    allow_reuse_address = True

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except OSError:
        return "Không xác định"
    finally:
        s.close()

ip = get_local_ip()

print("=" * 45)
print("       AIRPLANE MODE - LIMBO")
print("          CHAT LYRIC SERVER")
print("=" * 45)
print(f"\n[OK] Server đang chạy tại cổng {PORT}")
print(f"\n[PC] http://127.0.0.1:{PORT}/chat.html")
print(f"[PHONE] http://{ip}:{PORT}/chat.html")
print("\nMở địa chỉ PHONE trên điện thoại.")
print("Nhấn Ctrl + C để tắt server.")
print("=" * 45)

webbrowser.open(f"http://127.0.0.1:{PORT}/chat.html")

try:
    server = Server(("0.0.0.0", PORT),
                    http.server.SimpleHTTPRequestHandler)
    server.serve_forever()
except KeyboardInterrupt:
    print("\n[STOP] Đã tắt server.")
