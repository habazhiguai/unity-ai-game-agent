from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

CODE_PROMPT = """
Generate clean Unity C# scripts.
Only output raw code.
"""

def generate_scripts(plan):

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": CODE_PROMPT
            },
            {
                "role": "user",
                "content": str(plan)
            }
        ]
    )

    code = response.choices[0].message.content

    output_path = "../unity/Assets/Scripts/GeneratedPlayer.cs"

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(code)

    return output_path
