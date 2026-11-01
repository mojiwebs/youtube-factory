# agents/image_prompt_agent.py

import ollama


def image_prompt_agent(script: str, idea: dict):
    print("\n=== Image Prompt Agent started ===")

    prompt = f"""
You are the Image Prompt Agent for Little Letter Lane.

Your job is to turn a script into clear image generation prompts for a cute 2D cartoon style.

Style rules:
- Cute 2D cartoon
- Soft pastel colours
- Darker-skinned main child character
- Friendly animals when needed
- Clean, simple backgrounds
- Vertical 9:16 format

Idea title: {idea.get("title")}
Idea type: {idea.get("type", "normal")}

Script:
{script}

Create 5 to 7 image prompts that cover the main scenes.
Number them clearly.

Also add at the end:
Recommended Method: A (full AI scenes) or B (hybrid - character + CapCut motion)
"""

    response = ollama.chat(
        model="llama3.2:1b", messages=[{"role": "user", "content": prompt}]
    )

    result = response["message"]["content"]
    print("=== Image Prompts ===")
    print(result)
    print("=== End of Image Prompts ===\n")
    return result
