import json
import math
from pathlib import Path
from flask import Flask, render_template, request, abort, jsonify

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "personalities.json"
MOVIES_FILE = BASE_DIR / "data" / "movies.json"
PERS_IMG_DIR = BASE_DIR / "static" / "images" / "personalities"
MOVIES_IMG_DIR = BASE_DIR / "static" / "images" / "movies"


def load_personalities():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    for p in data:
        img_path = PERS_IMG_DIR / p["image"]
        if img_path.exists() and img_path.stat().st_size > 500:
            p["image_url"] = f"/static/images/personalities/{p['image']}"
            p["has_real_image"] = True
        else:
            p["image_url"] = "/static/images/default-portrait.svg"
            p["has_real_image"] = False
    return data


def load_movies():
    if not MOVIES_FILE.exists():
        return []
    with open(MOVIES_FILE, "r", encoding="utf-8") as f:
        movies = json.load(f)
    for m in movies:
        img_path = MOVIES_IMG_DIR / m["poster"]
        if img_path.exists() and img_path.stat().st_size > 500:
            m["poster_url"] = f"/static/images/movies/{m['poster']}"
            m["backdrop_url"] = f"/static/images/movies/{m['poster']}"
        else:
            m["poster_url"] = "/static/images/default-movie.svg"
            m["backdrop_url"] = "/static/images/default-movie.svg"
    return movies


def get_categories_summary(people):
    cats = {}
    for p in people:
        cat = p["category"]
        if cat not in cats:
            cats[cat] = {
                "name": cat,
                "count": 0,
                "image_url": p["image_url"],
                "has_real": p["has_real_image"],
            }
        elif not cats[cat]["has_real"] and p["has_real_image"]:
            cats[cat]["image_url"] = p["image_url"]
            cats[cat]["has_real"] = True
        cats[cat]["count"] += 1
    return list(cats.values())


@app.route("/")
def index():
    people = load_personalities()
    movies = load_movies()

    hero_slides = [p for p in people if p.get("featured") and p["has_real_image"]][:6]
    if not hero_slides:
        hero_slides = people[:6]

    featured = [p for p in people if p.get("featured")][:8]
    recently_added = [p for p in people if p.get("recently_added")][:8]
    popular = [p for p in people if p.get("popular")][:8]
    categories = get_categories_summary(people)
    inspirational = [p for p in people if p.get("quotes")][:4]
    featured_movies = movies[:8]

    return render_template(
        "index.html",
        hero_slides=hero_slides,
        featured=featured,
        recently_added=recently_added,
        popular=popular,
        categories=categories,
        inspirational=inspirational,
        featured_movies=featured_movies,
        total_count=len(people),
        total_movies=len(movies),
    )


@app.route("/explore")
def explore():
    people = load_personalities()
    movies = load_movies()
    query = request.args.get("q", "").strip()
    category = request.args.get("category", "").strip()
    country = request.args.get("country", "").strip()
    sort = request.args.get("sort", "").strip()
    page = request.args.get("page", 1, type=int)
    per_page = 12

    filtered = people
    matching_movies = []
    if query:
        q_lower = query.lower()
        filtered = [
            p for p in filtered
            if q_lower in p["name"].lower()
            or q_lower in p["profession"].lower()
            or q_lower in p["nationality"].lower()
            or q_lower in p["birthplace"].lower()
            or q_lower in p["category"].lower()
        ]
        matching_movies = [
            m for m in movies
            if q_lower in m["title"].lower()
            or q_lower in m["director"].lower()
            or q_lower in m["genre"].lower()
            or q_lower in m["language"].lower()
            or q_lower in m["category"].lower()
        ][:4]

    if category:
        filtered = [p for p in filtered if p["category"].lower() == category.lower()]
    if country:
        c_lower = country.lower()
        filtered = [p for p in filtered if c_lower in p["nationality"].lower()]

    if sort == "az":
        filtered = sorted(filtered, key=lambda x: x["name"].lower())
    elif sort == "za":
        filtered = sorted(filtered, key=lambda x: x["name"].lower(), reverse=True)

    total_results = len(filtered)
    total_pages = max(1, math.ceil(total_results / per_page))
    page = max(1, min(page, total_pages))
    start = (page - 1) * per_page
    end = start + per_page
    paginated = filtered[start:end]

    categories = sorted({p["category"] for p in people})
    countries = sorted({p["nationality"] for p in people})

    return render_template(
        "explore.html",
        personalities=paginated,
        matching_movies=matching_movies,
        total_results=total_results,
        page=page,
        total_pages=total_pages,
        query=query,
        selected_category=category,
        selected_country=country,
        selected_sort=sort,
        categories=categories,
        countries=countries,
    )


@app.route("/movies")
def movies_list():
    movies = load_movies()
    query = request.args.get("q", "").strip()
    category = request.args.get("category", "").strip()
    language = request.args.get("language", "").strip()

    filtered = movies
    if query:
        q_lower = query.lower()
        filtered = [
            m for m in filtered
            if q_lower in m["title"].lower()
            or q_lower in m["director"].lower()
            or q_lower in m["genre"].lower()
            or any(q_lower in c.lower() for c in m["cast"])
        ]
    if category:
        filtered = [m for m in filtered if m["category"].lower() == category.lower()]
    if language:
        filtered = [m for m in filtered if m["language"].lower() == language.lower()]

    categories = sorted({m["category"] for m in movies})
    languages = sorted({m["language"] for m in movies})

    return render_template(
        "movies.html",
        movies=filtered,
        total_results=len(filtered),
        query=query,
        selected_category=category,
        selected_language=language,
        categories=categories,
        languages=languages,
    )


@app.route("/movie/<slug>")
def movie_detail(slug):
    movies = load_movies()
    movie = next((m for m in movies if m["slug"] == slug), None)
    if not movie:
        abort(404)
    related = [m for m in movies if m["slug"] != slug and m["category"] == movie["category"]][:4]
    return render_template("movie_detail.html", movie=movie, related=related)


@app.route("/category/<path:category_name>")
def category_view(category_name):
    people = load_personalities()
    query = request.args.get("q", "").strip()
    country = request.args.get("country", "").strip()
    sort = request.args.get("sort", "").strip()
    page = request.args.get("page", 1, type=int)
    per_page = 12

    filtered = [p for p in people if p["category"].lower() == category_name.lower()]
    if query:
        q_lower = query.lower()
        filtered = [
            p for p in filtered
            if q_lower in p["name"].lower()
            or q_lower in p["profession"].lower()
            or q_lower in p["nationality"].lower()
        ]
    if country:
        filtered = [p for p in filtered if country.lower() in p["nationality"].lower()]

    if sort == "az":
        filtered = sorted(filtered, key=lambda x: x["name"].lower())
    elif sort == "za":
        filtered = sorted(filtered, key=lambda x: x["name"].lower(), reverse=True)

    total_results = len(filtered)
    total_pages = max(1, math.ceil(total_results / per_page))
    page = max(1, min(page, total_pages))
    start = (page - 1) * per_page
    paginated = filtered[start:start + per_page]

    categories = sorted({p["category"] for p in people})
    countries = sorted({p["nationality"] for p in people})
    return render_template(
        "explore.html",
        personalities=paginated,
        matching_movies=[],
        total_results=total_results,
        page=page,
        total_pages=total_pages,
        query=query,
        selected_category=category_name,
        selected_country=country,
        selected_sort=sort,
        categories=categories,
        countries=countries,
    )


@app.route("/personality/<slug>")
def profile(slug):
    people = load_personalities()
    person = next((p for p in people if p["slug"] == slug), None)
    if not person:
        abort(404)

    related = [
        p for p in people
        if p["slug"] != slug and p["category"] == person["category"]
    ][:4]

    return render_template("profile.html", person=person, related=related)


@app.route("/api/search")
def api_search():
    people = load_personalities()
    q = request.args.get("q", "").strip().lower()
    if not q:
        return jsonify([])
    matches = [
        {
            "slug": p["slug"],
            "name": p["name"],
            "profession": p["profession"],
            "category": p["category"],
            "image_url": p["image_url"],
        }
        for p in people
        if q in p["name"].lower() or q in p["profession"].lower() or q in p["category"].lower()
    ][:8]
    return jsonify(matches)


@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
