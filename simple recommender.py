"""
Simple Recommendation System
=============================
A content-based recommender that matches a user's stated interests
against a catalog of items using similarity scoring.

Run it with:
    python simple_recommender.py
"""

# ---------------------------------------------------------------------
# 1. THE CATALOG
# ---------------------------------------------------------------------
# Each item is described by a set of "tags" (its features/attributes).
# This is the "content" in content-based filtering.

CATALOG = [
    {"title": "The Pragmatic Programmer", "tags": {"coding", "career", "practical"}},
    {"title": "Clean Code",                "tags": {"coding", "practical", "design"}},
    {"title": "Atomic Habits",             "tags": {"self-help", "productivity", "practical"}},
    {"title": "Sapiens",                   "tags": {"history", "science", "big-ideas"}},
    {"title": "Deep Work",                 "tags": {"productivity", "career", "focus"}},
    {"title": "The Design of Everyday Things", "tags": {"design", "psychology", "practical"}},
    {"title": "Thinking, Fast and Slow",   "tags": {"psychology", "science", "big-ideas"}},
    {"title": "Dune",                      "tags": {"fiction", "sci-fi", "big-ideas"}},
    {"title": "Project Hail Mary",         "tags": {"fiction", "sci-fi", "science"}},
    {"title": "The Lean Startup",          "tags": {"career", "productivity", "practical"}},
]


# ---------------------------------------------------------------------
# 2. THE SIMILARITY FUNCTION
# ---------------------------------------------------------------------
# Jaccard similarity compares two sets by asking:
# "Of everything mentioned between these two sets, how much do they
#  actually share?"
#
#           |A ∩ B|      (shared elements)
#   J(A,B) = -------  =  -----------------------
#           |A ∪ B|      (all elements combined)
#
# Score of 1.0 = identical sets. Score of 0.0 = nothing in common.

def jaccard_similarity(set_a: set, set_b: set) -> float:
    if not set_a or not set_b:
        return 0.0
    intersection = set_a & set_b
    union = set_a | set_b
    return len(intersection) / len(union)


# ---------------------------------------------------------------------
# 3. THE MATCHING / RANKING LOGIC
# ---------------------------------------------------------------------
# Score every item against the user's interests, keep only items with
# some overlap, then sort by score (best matches first).

def recommend(user_interests: set, catalog: list, top_n: int = 5) -> list:
    scored_items = []

    for item in catalog:
        score = jaccard_similarity(user_interests, item["tags"])
        if score > 0:  # ignore items with zero overlap
            matched_tags = user_interests & item["tags"]
            scored_items.append((item["title"], score, matched_tags))

    # Sort by similarity score, highest first
    scored_items.sort(key=lambda x: x[1], reverse=True)

    return scored_items[:top_n]


# ---------------------------------------------------------------------
# 4. USER INPUT
# ---------------------------------------------------------------------

def get_user_interests() -> set:
    all_tags = sorted({tag for item in CATALOG for tag in item["tags"]})

    print("Available interests:")
    for i, tag in enumerate(all_tags, 1):
        print(f"  {i}. {tag}")

    raw = input("\nEnter the numbers of your interests, separated by commas: ")

    chosen = set()
    for token in raw.split(","):
        token = token.strip()
        if token.isdigit():
            idx = int(token) - 1
            if 0 <= idx < len(all_tags):
                chosen.add(all_tags[idx])

    return chosen


# ---------------------------------------------------------------------
# 5. DISPLAY RESULTS
# ---------------------------------------------------------------------

def display_recommendations(results: list) -> None:
    if not results:
        print("\nNo matches found. Try picking different interests.")
        return

    print(f"\nTop {len(results)} recommendations for you:\n")
    for rank, (title, score, matched_tags) in enumerate(results, 1):
        percent = round(score * 100)
        print(f"{rank}. {title}  ({percent}% match)")
        print(f"   matched on: {', '.join(sorted(matched_tags))}")


# ---------------------------------------------------------------------
# 6. MAIN PROGRAM
# ---------------------------------------------------------------------

def main():
    print("=" * 50)
    print(" SIMPLE RECOMMENDATION SYSTEM")
    print("=" * 50)

    interests = get_user_interests()

    if not interests:
        print("\nNo valid interests selected. Exiting.")
        return

    print(f"\nYour interests: {', '.join(sorted(interests))}")

    results = recommend(interests, CATALOG, top_n=5)
    display_recommendations(results)


if __name__ == "__main__":
    main()