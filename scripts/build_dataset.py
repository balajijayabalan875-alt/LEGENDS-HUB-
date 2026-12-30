import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from data.part1 import PART1
from data.part2 import PART2
from data.part3 import PART3
from data.part4 import PART4
from data.part5 import PART5
from data.part6 import PART6

REQUIRED_FIELDS = [
    "slug", "name", "image", "dob", "dod", "nationality", "birthplace",
    "profession", "category", "early_life", "education", "career_journey",
    "major_contributions", "achievements", "awards", "quotes",
    "interesting_facts", "timeline", "featured", "popular", "recently_added"
]

def main():
    all_people = PART1 + PART2 + PART3 + PART4 + PART5 + PART6
    seen_slugs = set()
    seen_names = set()
    seen_images = set()

    for idx, p in enumerate(all_people):
        for field in REQUIRED_FIELDS:
            if field not in p:
                raise ValueError(f"Missing field '{field}' in entry {idx}: {p.get('name')}")
        if p["slug"] in seen_slugs:
            raise ValueError(f"Duplicate slug: {p['slug']}")
        if p["name"] in seen_names:
            raise ValueError(f"Duplicate name: {p['name']}")
        if p["image"] in seen_images:
            raise ValueError(f"Duplicate image: {p['image']}")
        seen_slugs.add(p["slug"])
        seen_names.add(p["name"])
        seen_images.add(p["image"])

    out_path = Path(__file__).resolve().parent.parent / "data" / "personalities.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_people, f, indent=2, ensure_ascii=False)

    print(f"Successfully wrote {len(all_people)} unique personalities to {out_path}")
    cats = {}
    for p in all_people:
        cats[p["category"]] = cats.get(p["category"], 0) + 1
    for cat, count in cats.items():
        print(f"  - {cat}: {count}")

if __name__ == "__main__":
    main()
