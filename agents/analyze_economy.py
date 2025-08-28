# agents/analyze_economy.py

def analyze_economy(economy_data: dict):
    currencies = economy_data.get("currencies", [])
    items = economy_data.get("shop_items", [])
    suggestions = []

    if "soft" in currencies and "hard" in currencies:
        suggestions.append("💱 Maintain a soft-to-hard currency ratio near 100:1 for perceived value balance.")
    elif "hard" in currencies:
        suggestions.append("💎 Introduce soft currency to support grinding and reduce IAP friction.")

    if "progress unlocks" in items:
        suggestions.append("⏳ Introduce 'time gates' or 'energy systems' to enhance pacing and monetization.")

    if "skins" in items:
        suggestions.append("🎨 Highlight cosmetic items during win screens to drive aesthetic aspiration.")

    if "boosters" in items:
        suggestions.append("🚀 Bundle boosters in time-limited offers to increase urgency and conversion.")

    suggestions.append("🧠 Consider segmenting IAP bundles by player behavior (whales vs. midspenders).")

    return {
        "title": "Untitled Game",
        "genre": "casual",
        "currencies": currencies,
        "suggestions": suggestions
    }
