def analyze_client_input(client_data):
    title = client_data.get('title', 'Untitled')
    problem = client_data.get('problem', '')
    advice = f"[🧠 Strategy Insight] For the game '{title}', consider reviewing your FTUE (first time user experience) if drop-off happens before level 5. Add incentives or social proof to hold player interest early. For monetization, increase rewarded ad density during natural pauses in gameplay."
    return advice
