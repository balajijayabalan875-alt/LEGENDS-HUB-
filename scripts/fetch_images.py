import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "personalities.json"
MOVIES_PATH = ROOT / "data" / "movies.json"
PERS_DIR = ROOT / "static" / "images" / "personalities"
MOVIES_DIR = ROOT / "static" / "images" / "movies"
PERS_DIR.mkdir(parents=True, exist_ok=True)
MOVIES_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "LegendsHubEncyclopedia/1.0 (educational project)"
}

DEFAULT_MOVIE_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 600" width="400" height="600">
  <defs>
    <linearGradient id="mbg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#1e1e1e"/>
      <stop offset="100%" stop-color="#0a0a0a"/>
    </linearGradient>
  </defs>
  <rect width="400" height="600" fill="url(#mbg)"/>
  <rect x="40" y="60" width="320" height="480" fill="none" stroke="#d4af37" stroke-width="2" rx="8"/>
  <circle cx="200" cy="270" r="48" fill="none" stroke="#d4af37" stroke-width="2"/>
  <polygon points="185,248 185,292 225,270" fill="#d4af37"/>
  <text x="200" y="370" font-family="Georgia, serif" font-size="18" fill="#d4af37" text-anchor="middle" letter-spacing="3">LEGENDARY CINEMA</text>
</svg>"""


def fetch_wiki_image(query: str) -> str | None:
    title = urllib.parse.quote(query.replace(" ", "_"))
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{title}"
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if "thumbnail" in data and "source" in data["thumbnail"]:
                return data["thumbnail"]["source"]
            if "originalimage" in data and "source" in data["originalimage"]:
                return data["originalimage"]["source"]
    except Exception:
        pass

    # Fallback: Wikipedia search API with pageimages
    search_q = urllib.parse.quote(query)
    search_url = (
        f"https://en.wikipedia.org/w/api.php?action=query&generator=search"
        f"&gsrsearch={search_q}&gsrlimit=1&prop=pageimages&pithumbsize=600&format=json"
    )
    req2 = urllib.request.Request(search_url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req2, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            pages = data.get("query", {}).get("pages", {})
            for page in pages.values():
                if "thumbnail" in page and "source" in page["thumbnail"]:
                    return page["thumbnail"]["source"]
    except Exception:
        pass
    return None


def download_image(url: str, dest: Path) -> bool:
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            content = resp.read()
            if len(content) < 800:
                return False
            dest.write_bytes(content)
            return True
    except Exception:
        return False


def main():
    (ROOT / "static" / "images" / "default-movie.svg").write_text(DEFAULT_MOVIE_SVG, encoding="utf-8")

    people = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    p_dl, p_skip, p_fail = 0, 0, []
    for p in people:
        dest = PERS_DIR / p["image"]
        if dest.exists() and dest.stat().st_size > 800:
            p_skip += 1
            continue
        img_url = fetch_wiki_image(p["name"])
        if img_url and download_image(img_url, dest):
            p_dl += 1
        else:
            p_fail.append(p["name"])
        time.sleep(0.05)

    movies = json.loads(MOVIES_PATH.read_text(encoding="utf-8"))
    m_dl, m_skip, m_fail = 0, 0, []
    for m in movies:
        dest = MOVIES_DIR / m["poster"]
        if dest.exists() and dest.stat().st_size > 800:
            m_skip += 1
            continue
        img_url = fetch_wiki_image(f"{m['title']} ({m['year']} film)") or fetch_wiki_image(f"{m['title']} (film)") or fetch_wiki_image(m["title"])
        if img_url and download_image(img_url, dest):
            m_dl += 1
        else:
            m_fail.append(m["title"])
        time.sleep(0.05)

    print(f"Personalities -> Downloaded: {p_dl}, Skipped: {p_skip}, Failed: {len(p_fail)}")
    print(f"Movies -> Downloaded: {m_dl}, Skipped: {m_skip}, Failed: {len(m_fail)}")


if __name__ == "__main__":
    main()
