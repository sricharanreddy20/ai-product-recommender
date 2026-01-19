import json
import random
from collections import defaultdict

DATA_PATH = "data/processed/computers_reviews.json"
K = 10
TEST_RATIO = 0.2
MAX_USERS = 2000  # keeps runtime fast


def load_data():
    print("Loading review data...")
    user_items = defaultdict(list)

    with open(DATA_PATH, "r") as f:
        for line in f:
            record = json.loads(line)
            user = record.get("reviewerID")
            asin = record.get("asin")
            rating = record.get("overall")

            if user and asin and rating:
                user_items[user].append((asin, rating))

    print(f"Total users loaded: {len(user_items)}")
    return user_items


def train_test_split(user_items):
    train = defaultdict(list)
    test = defaultdict(list)

    users = list(user_items.keys())
    random.shuffle(users)
    users = users[:MAX_USERS]

    for user in users:
        items = user_items[user]
        if len(items) < 5:
            continue

        random.shuffle(items)
        split = int(len(items) * (1 - TEST_RATIO))
        train[user] = items[:split]
        test[user] = items[split:]

    print(f"Train users: {len(train)}")
    print(f"Test users: {len(test)}")
    return train, test


def build_item_popularity(train):
    counts = defaultdict(int)
    ratings = defaultdict(list)

    for user, items in train.items():
        for asin, rating in items:
            counts[asin] += 1
            ratings[asin].append(rating)

    popularity = {
        asin: (counts[asin], sum(ratings[asin]) / len(ratings[asin]))
        for asin in counts
    }

    return popularity


def recommend(user, train, popularity):
    seen = {asin for asin, _ in train[user]}

    candidates = [
        (asin, count, avg)
        for asin, (count, avg) in popularity.items()
        if asin not in seen
    ]

    candidates.sort(key=lambda x: (x[1], x[2]), reverse=True)
    return [asin for asin, _, _ in candidates[:K]]


def evaluate():
    data = load_data()
    train, test = train_test_split(data)
    popularity = build_item_popularity(train)

    hits = 0
    total_relevant = 0
    total_recommended = 0
    users_evaluated = 0

    for user in test:
        if user not in train or not test[user]:
            continue

        true_items = {asin for asin, _ in test[user]}
        recs = recommend(user, train, popularity)

        if not recs:
            continue

        hit_count = len(true_items & set(recs))
        hits += hit_count
        total_relevant += len(true_items)
        total_recommended += len(recs)
        users_evaluated += 1

    precision = hits / total_recommended if total_recommended else 0
    recall = hits / total_relevant if total_relevant else 0
    hit_rate = hits / users_evaluated if users_evaluated else 0

    print("\n=== OFFLINE EVALUATION RESULTS ===")
    print(f"Users evaluated: {users_evaluated}")
    print(f"Hit Rate @ {K}: {hit_rate:.4f}")
    print(f"Precision @ {K}: {precision:.4f}")
    print(f"Recall @ {K}: {recall:.4f}")


if __name__ == "__main__":
    evaluate()