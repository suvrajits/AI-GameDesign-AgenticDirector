from economy_tuner_agent import analyze_economy

sample_input = {
    "currencies": ["soft", "hard"],
    "shop_items": ["skins", "boosters", "lives"],
    "progression": "Level-based with unlockable drones",
    "monetization": "IAP + rewarded ads"
}

result = analyze_economy(sample_input)
print(result)