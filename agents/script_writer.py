# agents/script_writer.py

import ollama


def script_writer(channel: str, idea: dict):
    print(f"\n=== Script Writer Agent started ===")
    print(f"Writing script for: {idea.get('title')} ({idea.get('type', 'normal')})\n")

    idea_type = idea.get("type", "normal")

    extra = ""
    if idea_type == "interactive":
        extra = """
This is an INTERACTIVE video.
Include clear moments where the child can participate (e.g. "Can you find it?", "Say it with me!").
"""

    prompt = f"""
You are the Script Writer for Little Letter Lane.

Follow this EXACT structure:

1. HOOK (0-3 seconds) - Strong and exciting attention grabber
2. Entertain - Fun playful moment
3. Almost Overstimulate - One exciting peak, then quickly return to calm
4. Teach / Find - Show the letter only on objects that truly start with that letter
5. Celebrate - Happy ending + soft call to action

Hard rules:
- Age 1-5 years old
- Very simple language
- Only use relevant objects (example: for letter L use Lion, Leaf, Lamp, Lollipop, Ladder — never random objects)
- Keep total length between 20-35 seconds
- Cute 2D cartoon style feel

{extra}

Idea:
Title: {idea.get("title")}
Concept: {idea.get("concept")}
Exciting moment idea: {idea.get("edge_of_overstimulation_scene")}

Write the script in this format:

Scene 1 (0-3s) - HOOK:
Visual:
Voiceover:
On-screen text:

Scene 2 - Entertain:
Visual:
Voiceover:
On-screen text:

Scene 3 - Almost Overstimulate:
Visual:
Voiceover:
On-screen text:

Scene 4 - Teach/Find:
Visual:
Voiceover:
On-screen text:

Scene 5 - Celebrate:
Visual:
Voiceover:
On-screen text:

Total length: Xs
"""

    response = ollama.chat(
        model="llama3.2:1b", messages=[{"role": "user", "content": prompt}]
    )

    result = response["message"]["content"]
    print("=== Script Writer Result ===")
    print(result)
    print("=== End of Script ===\n")
    return result
