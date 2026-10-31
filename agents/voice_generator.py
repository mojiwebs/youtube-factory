# agents/voice_generator.py

import edge_tts
import asyncio
import os
from datetime import datetime


async def generate_voice(text: str, output_file: str):
    """
    Generate voice using Edge-TTS
    """
    # Good kid-friendly voices (you can change later)
    voice = "en-US-AnaNeural"  # Soft, young, friendly female voice
    # Other good options: "en-US-JennyNeural", "en-GB-SoniaNeural"

    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(output_file)


def voice_generator(script: str):
    print("\n=== Voice Generator started ===")

    # Extract only the spoken lines from the script (simple method)
    lines = []
    for line in script.splitlines():
        if line.strip().startswith("Voiceover:"):
            spoken = line.replace("Voiceover:", "").strip()
            if spoken:
                lines.append(spoken)

    full_text = " ".join(lines)

    if not full_text:
        print("No voiceover text found in script.")
        return None

    print("Text to speak:")
    print(full_text)
    print()

    # Create filename
    os.makedirs("outputs", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = f"outputs/{timestamp}_voice.mp3"

    # Generate the voice
    asyncio.run(generate_voice(full_text, output_file))

    print(f"Voice saved to: {output_file}")
    print("=== End of Voice Generator ===\n")

    return output_file
