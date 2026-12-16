"""Launch the Irish picture quiz locally with Python 3."""
import argparse
import base64
import json
import os
import secrets
import socket
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from ipaddress import IPv4Address
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def build_game():
    deck = json.loads((ROOT / "questions.json").read_text(encoding="utf-8-sig"))
    sounds = {}
    if not deck:
        raise ValueError("Add at least one question to questions.json")
    for q in deck:
        noun = q["noun"]
        if not noun or not all(q[k] for k in ("scene", "start", "phrase", "ending", "english", "why", "gender")):
            raise ValueError(f"Incomplete question for {noun}")
        clip = q.get("audio")
        if clip and clip not in sounds:
            path = ROOT / "audio_files" / "positions" / (clip + ".mp3")
            if path.is_file():
                sounds[clip] = "data:audio/mpeg;base64," + base64.b64encode(path.read_bytes()).decode()
            else:
                print(f"Skipping missing audio {path}")
    template = (ROOT / "game.html").read_text(encoding="utf-8")
    data = json.dumps(dict(deck=deck, sounds=sounds)).replace("<", r"\u003c")
    return template.replace("/*DATA*/", data)


def phone_handler(page, route):
    content = page.encode("utf-8")

    class GamePage(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path != route:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(content)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(content)

        def log_message(self, *args):
            pass

    return GamePage


def play_on_phone(page):
    addresses = socket.gethostbyname_ex(socket.gethostname())[2]
    hosts = [ip for ip in addresses if IPv4Address(ip).is_private
             and not IPv4Address(ip).is_loopback and not IPv4Address(ip).is_link_local]
    if not hosts:
        raise SystemExit("Connect to your home network or use --export instead.")
    route = "/" + secrets.token_hex(5)
    with ThreadingHTTPServer(("", 0), phone_handler(page, route)) as server:
        print("On the same trusted Wi-Fi, open a link below in your phone browser.")
        for host in hosts:
            print(f"http://{host}:{server.server_port}{route}")
        print("Press Ctrl+C to stop sharing.", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--phone", action="store_true", help="Share the game on your network")
    options.add_argument("--export", action="store_true", help="Save a portable HTML copy")
    args = parser.parse_args()
    page = build_game()
    if args.phone:
        play_on_phone(page)
        return
    if args.export:
        output = ROOT / "IrishQuiz.html"
        output.write_text(page, encoding="utf-8")
        print(output)
        return
    cache = Path(os.getenv("LOCALAPPDATA") or Path.home() / ".cache") / "IrishPictureQuiz"
    cache.mkdir(parents=True, exist_ok=True)
    output = cache / "practice.html"
    output.write_text(page, encoding="utf-8")
    url = output.as_uri()
    print(url)
    webbrowser.open(url)


if __name__ == "__main__":
    main()
