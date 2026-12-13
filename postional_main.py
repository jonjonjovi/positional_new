"""Launch the Irish picture quiz locally with Python 3."""
import base64
import json
import os
import webbrowser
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


if __name__ == "__main__":
    page = build_game()
    cache = Path(os.getenv("LOCALAPPDATA") or Path.home() / ".cache") / "IrishPictureQuiz"
    cache.mkdir(parents=True, exist_ok=True)
    output = cache / "practice.html"
    output.write_text(page, encoding="utf-8")
    url = output.as_uri()
    print(url)
    webbrowser.open(url)
