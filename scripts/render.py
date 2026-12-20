"""Build a single offline HTML file from a reviewed audience record."""
import argparse
from datetime import date
import json
from pathlib import Path
import re
from urllib.parse import urlsplit


def require(ok, message):
    if not ok:
        raise ValueError(message)


def record(obj, fields, optional=""):
    required = set(fields.split())
    require(isinstance(obj, dict) and required <= obj.keys()
            and obj.keys() <= required.union(optional.split()),
            f"Expected fields [{fields}] with optional [{optional}]")


def string(s):
    require(isinstance(s, str) and s.strip(), "Expected nonempty text")


def sequence(items):
    require(isinstance(items, list) and items, "Expected a nonempty array")


def validate(data):
    record(data, "edition period coverage takeaway chapters", "displayName")
    require(data["edition"] == "public", "Build only from a reviewed public record")
    for field in ("period", "coverage", "takeaway", "displayName"):
        if field in data:
            string(data[field])
    sequence(data["chapters"])
    ids = set()
    for chapter in data["chapters"]:
        record(chapter, "title color scenes")
        string(chapter["title"])
        color = chapter["color"]
        require(isinstance(color, str) and re.fullmatch(r"#[a-fA-F0-9]{6}", color),
                "Expected a six-digit hex color")
        sequence(chapter["scenes"])
        for scene in chapter["scenes"]:
            record(scene, "id headline body", "label link quiz days")
            for key in ("id", "headline", "body", "label"):
                if key in scene:
                    string(scene[key])
            require(re.fullmatch(r"[a-z0-9-]+", scene["id"]) and scene["id"] not in ids,
                    "Use unique lowercase scene slugs")
            ids.add(scene["id"])
            require(len(scene.keys() & {"link", "quiz", "days"}) <= 1,
                    "Choose one feature per scene")
            if "link" in scene:
                link = scene["link"]
                record(link, "text url")
                string(link["text"])
                string(link["url"])
                url = urlsplit(link["url"])
                require(url.scheme == "https" and url.hostname and url.username is None
                        and not re.search(r"[\s\\\x00-\x1f]", link["url"]),
                        "Use a public HTTPS destination")
            if "quiz" in scene:
                quiz = scene["quiz"]
                record(quiz, "choices correct reveal")
                sequence(quiz["choices"])
                for choice in quiz["choices"]:
                    string(choice)
                n = len(quiz["choices"])
                require(2 <= n <= 4 and len(set(quiz["choices"])) == n
                        and type(quiz["correct"]) is int and 0 <= quiz["correct"] < n,
                        "Use 2–4 distinct choices and a zero-based answer index")
                string(quiz["reveal"])
            if "days" in scene:
                days = scene["days"]
                require(isinstance(days, dict) and days, "Expected date-keyed days")
                for key, day in days.items():
                    require(date.fromisoformat(key).isoformat() == key, "Use YYYY-MM-DD")
                    record(day, "files highlight")
                    count = day["files"]
                    require(count is None or (type(count) is int and count >= 0),
                            "File counts must be nonnegative integers or null")
                    if day["highlight"] is not None:
                        string(day["highlight"])


def unique_pairs(items):
    require(len(items) == len(dict(items)), "Duplicate JSON key")
    return dict(items)


def build(source, output):
    data = json.loads(source.read_text(encoding="utf-8"), object_pairs_hook=unique_pairs)
    validate(data)
    template = (Path(__file__).resolve().parents[1] / "assets/story.html").read_text(encoding="utf-8")
    marker = "__PUBLIC_STORY__"
    require(template.count(marker) == 1, "Expected one story placeholder")
    payload = json.dumps(data, ensure_ascii=True, separators=(",", ":")).replace("<", "\\u003c")
    require(output.suffix.lower() == ".html" and output.resolve() != source.resolve(),
            "Choose a separate .html output")
    output.write_text(template.replace(marker, payload), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    build(args.source, args.output)
