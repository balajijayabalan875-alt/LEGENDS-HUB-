import json
import time
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "personalities.json"
PERS_DIR = ROOT / "static" / "images" / "personalities"

HEADERS = {
    "User-Agent": "LegendsHubEncyclopedia/1.0 (educational project)"
}


def ascii_name(s: str) -> str:
    return "".join(
        c for c in unicodedata.normalize("NFKD", s)
        if not unicodedata.combining(c)
    )


def search_wiki_top3(query: str) -> str | None:
    q = urllib.parse.quote(query)
    url = (
        f"https://en.wikipedia.org/w/api.php?action=query&generator=search"
        f"&gsrsearch={q}&gsrlimit=3&prop=pageimages&pithumbsize=600&format=json"
    )
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            pages = data.get("query", {}).get("pages", {})
            for page in sorted(pages.values(), key=lambda x: x.get("index", 99)):
                if "thumbnail" in page and "source" in page["thumbnail"]:
                    return page["thumbnail"]["source"]
    except Exception:
        pass
    return None


def search_commons(query: str) -> str | None:
    q = urllib.parse.quote(query)
    url = (
        f"https://commons.wikimedia.org/w/api.php?action=query&generator=search"
        f"&gsrnamespace=6&gsrsearch={q}&gsrlimit=3&prop=imageinfo&iiprop=url&iiurlwidth=600&format=json"
    )
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            pages = data.get("query", {}).get("pages", {})
            for page in sorted(pages.values(), key=lambda x: x.get("index", 99)):
                info = page.get("imageinfo", [{}])[0]
                if "thumburl" in info:
                    return info["thumburl"]
                if "url" in info:
                    return info["url"]
    except Exception:
        pass
    return None


def download_image(url: str, dest: Path) -> bool:
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            content = resp.read()
            if len(content) < 800:
                return False
            dest.write_bytes(content)
            return True
    except Exception:
        return False


def main():
    people = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    missing = [p for p in people if not (PERS_DIR / p["image"]).exists() or (PERS_DIR / p["image"]).stat().st_size < 800]
    print(f"Found {len(missing)} missing portraits.")

    fixed = 0
    still_missing = []
    for p in missing:
        dest = PERS_DIR / p["image"]
        name = p["name"]
        plain = ascii_name(name)
        url = (
            search_wiki_top3(name)
            or search_wiki_top3(plain)
            or search_wiki_top3(f"{plain} {p['profession'].split(',')[0]}")
            or search_commons(plain)
        )
        if url and download_image(url, dest):
            fixed += 1
        else:
            still_missing.append(name)
        time.sleep(0.05)

    print(f"Fixed: {fixed}, Still missing: {len(still_missing)}")
    if still_missing:
        print("Still missing:", ", ".join(still_missing))


if __name__ == "__main__":
    main()
