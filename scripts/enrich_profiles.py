import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "personalities.json"

CATEGORY_CHARACTERISTICS = {
    "Scientists and Inventors": ["Analytical rigor", "Relentless curiosity", "Experimental precision", "Independent thinking"],
    "Indian Freedom Fighters": ["Unwavering patriotism", "Moral courage", "Resilience under adversity", "Inspiring leadership"],
    "World Leaders": ["Strategic vision", "Decisive leadership", "Public oratory", "Resilience in crisis"],
    "Indian Political Leaders": ["Constitutional commitment", "Public service dedication", "Strategic governance", "Oratorical skill"],
    "Sportspersons": ["Exceptional discipline", "Competitive determination", "Mental toughness", "Consistent excellence"],
    "Football Legends": ["Tactical intelligence", "Technical mastery", "Big-match composure", "Team leadership"],
    "Indian Actors": ["Expressive versatility", "Screen charisma", "Dedication to craft", "Cultural connect"],
    "International Actors": ["Transformative acting range", "Emotional depth", "Professional discipline", "Screen presence"],
    "Malayalam Cinema Personalities": ["Naturalistic performance", "Nuanced expression", "Artistic integrity", "Versatility"],
    "Writers and Poets": ["Literary imagination", "Observational depth", "Linguistic mastery", "Humanistic empathy"],
    "Musicians and Singers": ["Melodic mastery", "Emotional expression", "Creative innovation", "Vocal/instrumental discipline"],
    "Artists and Painters": ["Visual creativity", "Originality of style", "Attention to form and color", "Artistic fearlessness"],
    "Business Leaders": ["Entrepreneurial vision", "Calculated risk-taking", "Organizational leadership", "Long-term execution"],
    "Mathematicians": ["Abstract reasoning", "Pattern recognition", "Logical precision", "Intellectual persistence"],
    "Philosophers": ["Critical inquiry", "Ethical clarity", "Deep contemplation", "Conceptual originality"],
    "Social Reformers": ["Moral courage", "Empathy for the marginalized", "Persistence against prejudice", "Vision for equality"],
    "Humanitarians": ["Selfless compassion", "Service-driven leadership", "Resilience", "Global empathy"],
    "Space Scientists and Astronauts": ["Scientific precision", "Calm under pressure", "Pioneering spirit", "Collaborative teamwork"],
    "Technology Pioneers": ["Systems thinking", "Engineering creativity", "Problem-solving drive", "Forward-looking vision"],
    "Historical Personalities": ["Strategic command", "Historical foresight", "Charismatic authority", "Enduring willpower"],
}


def main():
    people = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    for p in people:
        if not p.get("characteristics"):
            p["characteristics"] = CATEGORY_CHARACTERISTICS.get(
                p["category"],
                ["Dedication", "Leadership", "Creativity", "Perseverance"]
            )
        if not p.get("legacy"):
            p["legacy"] = (
                f"{p['name']} left an enduring mark on {p['category'].lower()} through {p['major_contributions'].rstrip('.')}. "
                f"Their work continues to inspire future generations worldwide."
            )
    DATA_PATH.write_text(json.dumps(people, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Enriched {len(people)} personalities with characteristics and legacy.")


if __name__ == "__main__":
    main()
