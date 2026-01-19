import json
from collections import defaultdict, Counter

reviews_file = "data/processed/computers_reviews.json"
title_map_file = "data/processed/asin_to_title.json"

print("Loading ASIN → Title map...")
with open(title_map_file, "r") as f:
    asin_to_title = json.load(f)

print("Total titles loaded:", len(asin_to_title))

user_items = defaultdict(set)
item_users = defaultdict(set)
item_ratings = defaultdict(list)
item_review_counts = Counter()

print("\nBuilding user-item mappings (computers only)...")

with open(reviews_file, "r") as f:
    for i, line in enumerate(f, start=1):
        data = json.loads(line)

        user = data.get("reviewerID")
        item = data.get("asin")
        rating = data.get("overall")

        if user and item:
            user_items[user].add(item)
            item_users[item].add(user)
            item_review_counts[item] += 1
            if rating:
                item_ratings[item].append(rating)

        # Limit for demo speed
        if i == 500_000:
            break

print("Data loaded.")
print("Users:", len(user_items))
print("Items:", len(item_users))


def popular_recommendations(top_n=10):
    recommendations = []
    for item, count in item_review_counts.most_common(50):
        avg_rating = sum(item_ratings[item]) / len(item_ratings[item])
        if avg_rating < 3.5:
            continue
        title = asin_to_title.get(item, "Unknown Product")
        recommendations.append((title, item, round(avg_rating, 2), count))
        if len(recommendations) == top_n:
            break
    return recommendations


def recommend_for_user(target_user, top_n=10):
    if target_user not in user_items:
        return []

    target_items = user_items[target_user]
    candidate_scores = Counter()

    for item in target_items:
        for other_user in item_users[item]:
            if other_user == target_user:
                continue
            for other_item in user_items[other_user]:
                if other_item not in target_items:
                    candidate_scores[other_item] += 1

    recommendations = []

    for item, overlap_score in candidate_scores.items():
        avg_rating = sum(item_ratings[item]) / len(item_ratings[item])
        if avg_rating < 3.5:
            continue

        final_score = overlap_score * 0.7 + avg_rating * 0.3
        title = asin_to_title.get(item, "Unknown Product")

        recommendations.append(
            (title, item, round(final_score, 2), overlap_score, round(avg_rating, 2))
        )

    recommendations.sort(key=lambda x: x[2], reverse=True)
    return recommendations[:top_n]


# -------- CLI APP --------

print("\n==============================")
print(" COMPUTER PRODUCT RECOMMENDER ")
print("==============================")

user_id = input("Enter a user ID (or press Enter for demo): ").strip()

if user_id:
    recs = recommend_for_user(user_id, top_n=10)
    if recs:
        print("\n--- Personalized Recommendations ---")
        for title, asin, score, overlap, rating in recs:
            print(f"{title}")
            print(f"ASIN: {asin} | score: {score} | overlap: {overlap} | rating: {rating}")
            print("-" * 60)
    else:
        print("\nUser not found or no personalized data. Showing popular products instead...")
        recs = popular_recommendations(top_n=10)
else:
    print("\nNo user entered. Showing popular computer products...")
    recs = popular_recommendations(top_n=10)

print("\n--- Recommended Products ---")
for title, asin, rating, count in recs:
    print(f"{title}")
    print(f"ASIN: {asin} | rating: {rating} | reviews: {count}")
    print("-" * 60)