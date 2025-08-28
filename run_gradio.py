
import gradio as gr
from agents.supervisor import run_game_director_pipeline

def run_pipeline(game_idea):
    result = run_game_director_pipeline(game_idea)
    return str(result)

gr.Interface(fn=run_pipeline, inputs="text", outputs="text", title="GameDirectorAI").launch()
