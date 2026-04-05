from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os

PORT = 8000
ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    os.chdir(ROOT)
    server = ThreadingHTTPServer(("127.0.0.1", PORT), SimpleHTTPRequestHandler)
    print(f"Webbsidan körs på http://127.0.0.1:{PORT}")
    print("Tryck Ctrl+C för att stoppa servern.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServern stoppades.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
