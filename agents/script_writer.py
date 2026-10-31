# agents/script_writer.py

import ollama


def script_writer(channel: str, idea: dict):
    print(f"\n=== Script Writer Agent started ===")
    print(f"Writing script for: {idea.get('title')} ({idea.get('type', 'normal')})\n")

    idea_type = idea.get("type", "normal")

    if idea_type == "interactive":
        extra_instruction = """
This is an INTERACTIVE video.
Include clear moments where the child can participate, for example:
- "Can you find the letter?"
- "Say it with me!"
- "Which one is correct?"
Add short pauses so kids can respond.
"""
    else:
        extra_instruction = "This is a normal story/letter video."

    prompt = f"""
You are the Script Writer for Little Letter Lane.

Write a short script between 18 and 32 seconds.

Rules:
- Very simple language for ages 1-5
- Cute and playful
- One exciting moment that is almost overstimulating, then returns to calm
- Clear scene-by-scene format

{extra_instruction}

Idea:
Title: {idea.get("title")}
Concept: {idea.get("concept")}
Exciting moment: {idea.get("edge_of_overstimulation_scene")}

Use this format:

Scene 1 (0-3s):
Visual:
Voiceover:
On-screen text:

Scene 2 ...
"""

    response = ollama.chat(
        model="llama3.2:1b", messages=[{"role": "user", "content": prompt}]
    )

    result = response["message"]["content"]
    print("=== Script Writer Result ===")
    print(result)
    print("=== End of Script ===\n")
    return result
