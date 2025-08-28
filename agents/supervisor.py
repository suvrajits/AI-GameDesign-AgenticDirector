
from agents.gdd_writer_agent import generate_gdd
from agents.economy_planner_agent import suggest_economy_model

def run_game_director_pipeline(prompt):
    gdd = generate_gdd(prompt)
    economy = suggest_economy_model()
    gdd["economy"] = economy
    return gdd
