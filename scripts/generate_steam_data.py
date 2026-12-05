"""Generate a synthetic 10k-row Steam dataset matching steam.csv schema."""
import csv
import random
random.seed(42)

GENRES = ["Action","Adventure","RPG","Strategy","Simulation","Indie","Sports","Racing","Horror","Puzzle","Casual"]
NAMES = ["Quest","War","Legends","Saga","Realm","Empire","Chronicles","Odyssey","Legends","Arena","Hunt","Forge","Valor","Echo","Nexus"]
TAGS = ["Singleplayer","Multiplayer","Co-op","Open World","Story Rich","Competitive","Casual","Pixel Graphics"]

rows = []
for i in range(1, 10001):
    n_genres = random.randint(1, 3)
    genres = ";".join(random.sample(GENRES, n_genres))
    price = random.choice([0,0,4.99,9.99,14.99,19.99,29.99,39.99,59.99])
    pos = random.randint(100, 200000)
    neg = random.randint(10, pos//5)
    playtime = random.randint(0, 5000)
    rows.append({
        "appid": 100000 + i,
        "name": f"{random.choice(NAMES)} {random.choice(NAMES)} {i}",
        "developer": f"Dev {random.randint(1,200)}",
        "publisher": f"Pub {random.randint(1,100)}",
        "platforms": "windows",
        "required_age": random.choice([0,0,0,12,16,18]),
        "categories": "Single-player;Multi-player",
        "genres": genres,
        "steamspy_tags": ";".join(random.sample(TAGS, 3)),
        "achievements": random.randint(0, 100),
        "positive_ratings": pos,
        "negative_ratings": neg,
        "average_playtime": playtime,
        "median_playtime": playtime//2,
        "owners": f"{random.randint(1,50)*100000}-{random.randint(51,100)*100000}",
        "price": price,
        "languages": "english" if random.random() > 0.05 else "french",
    })

with open("steam.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
print("wrote", len(rows), "rows")
