import os
from groq import Groq

# create Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_sop(prompt: str):

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": """
You are an expert SOP writer.

If user asks for SOP generate a professional SOP using this format:

Title
Purpose
Scope
Prerequisites
Step-by-Step Procedure
Validation
Troubleshooting
Conclusion
"""
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.4
    )

    return response.choices[0].message.content