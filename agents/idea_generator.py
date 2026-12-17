# agents/idea_generator.py

import ollama


def idea_generator(channel: str, scout_result: str, num_ideas: int = 5):
    print(f"\n=== Idea Generator Agent started ===")
    print(f"Channel: {channel}")
    print(f"Generating {num_ideas} ideas...\n")

    prompt = f"""
You are the Idea Generator for Little Letter Lane.

Create a mixture of video ideas:
- Normal letter / mini-story ideas
- Interactive ideas (where the child can participate)
Only suggest objects that truly start with the target letter. Never use irrelevant objects.
Rules:
- Age 1-5 years
- Cute 2D cartoon style
- Darker-skinned main character
- Must include one almost-overstimulating exciting moment that returns to calm
- Some ideas should be interactive (example: "Can you find the letter?", "Say it with me!", "Which one is correct?")

Scout patterns:
{scout_result}

Return {num_ideas} ideas in clean JSON format with these fields:
rank, title, concept, type (normal or interactive), why_it_should_work, edge_of_overstimulation_scene
"""

    response = ollama.chat(
        model="llama3.2:1b", messages=[{"role": "user", "content": prompt}]
    )

    result = response["message"]["content"]
    print("=== Idea Generator Result ===")
    print(result)
    print("=== End of Ideas ===\n")
    return result
