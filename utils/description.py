"""Dynamic AI-style game description generator."""


def generate_description(row) -> str:
    """Generate a dynamic AI-style description from game attributes."""
    name = row["name"]
    genres = str(row["genres"]).replace(";", ", ")
    rating = row["rating_pct"]
    playtime = int(row["average_playtime"])
    price_inr = row["price_inr"]

    sentiment = (
        "universally loved" if rating >= 90 else
        "highly acclaimed" if rating >= 80 else
        "well-received" if rating >= 70 else
        "mixed-reviewed" if rating >= 50 else
        "polarizing"
    )

    playtime_desc = (
        "a quick pick-up-and-play experience" if playtime < 200 else
        "a moderately engaging journey" if playtime < 600 else
        "a deep, time-sinking adventure" if playtime < 1200 else
        "an endlessly replayable epic"
    )

    price_desc = (
        "free-to-play" if price_inr == 0 else
        f"budget-friendly at ₹{price_inr:.0f}" if price_inr < 500 else
        f"mid-range at ₹{price_inr:.0f}" if price_inr < 2000 else
        f"premium-priced at ₹{price_inr:.0f}"
    )

    desc = (
        f"**{name}** is a {sentiment} title in the **{genres}** space. "
        f"It offers {playtime_desc} with an average of **{playtime} minutes** "
        f"of gameplay, and is {price_desc}. "
    )

    categories = str(row.get("categories", "")) if hasattr(row, "get") else str(row["categories"]) if "categories" in getattr(row, "index", []) else ""
    if "Multiplayer" in str(row["genres"]) or "Multi-player" in categories:
        desc += "Its multiplayer component keeps the community thriving long after release. "

    if rating >= 85:
        desc += "Critics and players alike consistently praise this title as a must-play."
    elif rating >= 70:
        desc += "Most players find great value in this game's core experience."
    else:
        desc += "A niche title that resonates deeply with its dedicated fanbase."

    return desc
