from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
import json
from collections import defaultdict

app = FastAPI(title="AI Product Recommendation System")

# Enable CORS (allow frontend to call backend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Paths
REVIEWS_PATH = "data/processed/computers_reviews.json"
ASIN_TITLE_PATH = "data/processed/asin_to_title.json"

# In-memory stores
user_items = defaultdict(set)
item_users = defaultdict(set)
item_ratings = defaultdict(list)
asin_to_title = {}
popular_items = []

print("Loading ASIN → Title map...")
with open(ASIN_TITLE_PATH, "r") as f:
    asin_to_title = json.load(f)

print("Loading filtered reviews...")
with open(REVIEWS_PATH, "r") as f:
    for line in f:
        row = json.loads(line)
        user = row["reviewerID"]
        asin = row["asin"]
        rating = row["overall"]

        user_items[user].add(asin)
        item_users[asin].add(user)
        item_ratings[asin].append(rating)

print("Computing popular items...")
item_stats = []
for asin, ratings in item_ratings.items():
    avg_rating = sum(ratings) / len(ratings)
    count = len(ratings)
    if count >= 50 and avg_rating >= 3.5:
        item_stats.append((asin, avg_rating, count))

popular_items = sorted(item_stats, key=lambda x: (x[2], x[1]), reverse=True)[:10]

print("Backend ready.")

def recommend_for_user(user_id: str, top_k: int = 10):
    if user_id not in user_items:
        return format_popular()

    target_items = user_items[user_id]
    similarity_scores = defaultdict(int)

    for item in target_items:
        for other_user in item_users[item]:
            if other_user != user_id:
                similarity_scores[other_user] += 1

    candidate_items = defaultdict(int)

    for similar_user, overlap in similarity_scores.items():
        for item in user_items[similar_user]:
            if item not in target_items:
                candidate_items[item] += overlap

    scored_items = []
    for item, overlap in candidate_items.items():
        ratings = item_ratings[item]
        avg_rating = sum(ratings) / len(ratings)
        if avg_rating >= 3.5:
            final_score = (0.7 * overlap) + (0.3 * avg_rating)
            scored_items.append((item, final_score, overlap, avg_rating))

    ranked = sorted(scored_items, key=lambda x: x[1], reverse=True)[:top_k]

    results = []
    for asin, score, overlap, rating in ranked:
        results.append({
            "asin": asin,
            "title": asin_to_title.get(asin, "Unknown Product"),
            "final_score": round(score, 2),
            "overlap": overlap,
            "avg_rating": round(rating, 2)
        })

    return results if results else format_popular()

def format_popular():
    results = []
    for asin, rating, count in popular_items:
        results.append({
            "asin": asin,
            "title": asin_to_title.get(asin, "Unknown Product"),
            "avg_rating": round(rating, 2),
            "reviews": count
        })
    return results

@app.get("/health")
def health():
    return {"status": "ok", "message": "AI Product Recommendation System is running"}

@app.get("/recommend")
def recommend(user_id: Optional[str] = Query(default=None)):
    if user_id:
        return {
            "mode": "personalized",
            "user_id": user_id,
            "recommendations": recommend_for_user(user_id)
        }
    else:
        return {
            "mode": "popular",
            "recommendations": format_popular()
        }