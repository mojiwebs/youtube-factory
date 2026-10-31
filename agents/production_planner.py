# agents/production_planner.py

import ollama


def production_planner(channel: str, script: str, idea: dict = None):
    print(f"\n=== Production Planner started ===")

    idea_type = idea.get("type", "normal") if idea else "normal"

    prompt = f"""
You are the Production Planner for Little Letter Lane.

Script:
{script}

Video type: {idea_type}

List the assets needed in this format:

Voiceover needed:
- 

Main characters:
- 

Key scenes & visuals needed:
1. 
2. 
3. 

Recommended production method:
- Method A (Full AI cartoon scenes) or 
- Method B (Hybrid - AI characters + CapCut motion)

Style notes:
- Cute 2D cartoon
- Darker-skinned main character
- Soft colours
"""

    response = ollama.chat(
        model="llama3.2:1b", messages=[{"role": "user", "content": prompt}]
    )

    result = response["message"]["content"]
    print("=== Production Plan ===")
    print(result)
    print("=== End of Production Plan ===\n")
    return result
