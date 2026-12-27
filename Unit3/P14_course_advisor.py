"""Practical 14: Elective course recommendation from interests and skills."""
COURSES = {
    "Machine Learning": {"ai", "maths", "python"},
    "Web Development": {"web", "design", "javascript"},
    "Cyber Security": {"networking", "security", "linux"},
    "Data Analytics": {"data", "statistics", "python"},
    "Cloud Computing": {"networking", "cloud", "linux"},
}

def recommend(profile, top=3):
    scored = [(len(tags & profile) / len(tags), name, sorted(tags & profile))
              for name, tags in COURSES.items() if tags & profile]
    return sorted(scored, key=lambda x: (-x[0], x[1]))[:top]

if __name__ == "__main__":
    text = input("Enter interests/skills (comma separated): ")
    profile = {w.strip().lower() for w in text.split(",") if w.strip()}
    results = recommend(profile)
    if not results:
        print("No match. Try: python, ai, web, data, linux, security")
    for score, name, matched in results:
        print(f"{name}: {score:.0%} match ({', '.join(matched)})")
