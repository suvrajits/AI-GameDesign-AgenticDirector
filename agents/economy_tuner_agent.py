"""
Agent #3: Game Economy Tuner
Analyzes game economy metadata and suggests tuning improvements.
"""

import hashlib
from typing import Dict, List

# Example genre benchmarks (can be extended or replaced by vector DB lookup later)
GENRE_BENCHMARKS = {
    "casual": {
        "soft_to_hard_ratio": 100,
        "ideal_sink_types": ["upgrades", "revives", "decorations"],
        "gating_techniques": ["time gates", "energy systems"]
    },
    "strategy": {
        "soft_to_hard_ratio": 250,
        "ideal_sink_types": ["troop upgrades", "speed-ups", "limited offers"],
        "gating_techniques": ["build timers", "research locks"]
    }
}

def analyze_economy(game_data: Dict) -> Dict:
    title = game_data.get("title", "Untitled Game")
    genre = game_data.get("genre", "casual").lower()
    currencies = game_data.get("currencies", [])
    items = game_data.get("shop_items", [])
    progression = game_data.get("progression", "")
    sinks = game_data.get("sinks", [])
    sources = game_data.get("sources", [])

    benchmarks = GENRE_BENCHMARKS.get(genre, GENRE_BENCHMARKS["casual"])
    soft_to_hard = benchmarks["soft_to_hard_ratio"]
    suggestions = []

    if "soft" in currencies and "hard" in currencies:
        suggestions.append(f"💰 Maintain a soft-to-hard currency ratio near {soft_to_hard}:1 for perceived value balance.")

    for sink in sinks:
        if sink not in benchmarks["ideal_sink_types"]:
            suggestions.append(f"🧪 Consider adding sink type '{sink}' to better match {genre} genre patterns.")

    for gate in benchmarks["gating_techniques"]:
        if gate not in progression.lower():
            suggestions.append(f"🛑 Introduce '{gate}' in progression to enhance retention and monetization pacing.")

    if "value pack" not in " ".join(items).lower():
        suggestions.append("🎁 Add a 'value pack' IAP bundle to anchor perceived value and improve conversion.")

    return {
        "title": title,
        "genre": genre,
        "currencies": currencies,
        "suggestions": suggestions
    }