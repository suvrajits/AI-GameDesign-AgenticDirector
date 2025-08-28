from lib.templates.youtube_template import YOUTUBE_TEMPLATE
from lib.templates.linkedin_template import LINKEDIN_TEMPLATE

def generate_content(insight):
    youtube_script = YOUTUBE_TEMPLATE.replace("{insight}", insight)
    linkedin_post = LINKEDIN_TEMPLATE.replace("{insight}", insight)
    return {
        "youtube_script": youtube_script,
        "linkedin_post": linkedin_post
    }
