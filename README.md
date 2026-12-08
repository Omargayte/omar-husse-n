import os

from openai import OpenAI


def call_llm(prompt: str) -> str:
    """Call OpenRouter using the OpenAI-compatible SDK."""
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.environ["OPENROUTER_API_KEY"],
    )

    response = client.chat.completions.create(
        model=os.environ["OPENROUTER_MODEL"],
        messages=[
            {
                "role": "system",
                "content": (
                    "Respond with only a valid JSON object. "
                    "Do not wrap it in Markdown fences."
                ),
            },
            {"role": "user", "content": prompt},
        ],
    )

    content = response.choices[0].message.content
    if not content or not content.strip():
        raise RuntimeError("OpenRouter returned empty message content")

    return content
