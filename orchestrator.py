# orchestrator.py

from agents.viral_scout import viral_scout
from agents.idea_generator import idea_generator
from agents.script_writer import script_writer
from agents.metadata_agent import metadata_agent
from agents.production_planner import production_planner
from agents.voice_generator import voice_generator
from agents.image_prompt_agent import image_prompt_agent
import re
import os
from datetime import datetime


def extract_top_idea(ideas_text: str):
    try:
        title = re.search(r'"title":\s*"([^"]+)"', ideas_text)
        concept = re.search(r'"concept":\s*"([^"]+)"', ideas_text)
        edge = re.search(r'"edge_of_overstimulation_scene":\s*"([^"]+)"', ideas_text)
        type_match = re.search(r'"type":\s*"([^"]+)"', ideas_text)

        return {
            "title": title.group(1) if title else "Letter Adventure",
            "concept": concept.group(1) if concept else "A fun letter story",
            "edge_of_overstimulation_scene": edge.group(1)
            if edge
            else "Exciting moment then calm",
            "type": type_match.group(1) if type_match else "normal",
        }
    except:
        return {
            "title": "Letter F is for Friends",
            "concept": "Making a new friend",
            "edge_of_overstimulation_scene": "Fun play moment then calm",
            "type": "normal",
        }


def save_output(name: str, content: str):
    os.makedirs("outputs", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"outputs/{timestamp}_{name}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Saved: {filename}")


def run_pipeline(channel: str = "kids"):
    print("\n" + "=" * 50)
    print("YOUTUBE FACTORY ORCHESTRATOR")
    print("=" * 50 + "\n")

    # 1. Scout
    scout = viral_scout(channel)
    save_output("scout", scout)

    # 2. Ideas
    ideas = idea_generator(channel, scout)
    save_output("ideas", ideas)

    # 3. Script
    top_idea = extract_top_idea(ideas)
    print(f"Selected idea: {top_idea['title']} ({top_idea['type']})")
    script = script_writer(channel, top_idea)
    save_output("script", script)

    # 4. Metadata
    metadata = metadata_agent(channel, top_idea, script)
    save_output("metadata", metadata)

    # 5. Production Plan
    plan = production_planner(channel, script, top_idea)
    save_output("production_plan", plan)

    # 6. Voice
    voice_file = voice_generator(script)

    # 7. Image Prompts
    image_prompts = image_prompt_agent(script, top_idea)
    save_output("image_prompts", image_prompts)

    print("\nPipeline complete!")
    print("All text files + voice file saved in the outputs/ folder.")
    print("Next: Generate the images using the prompts, then assemble in CapCut.")


if __name__ == "__main__":
    run_pipeline("kids")
