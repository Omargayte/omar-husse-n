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
"""Call an LLM via OpenRouter, then parse and validate its JSON response."""

from __future__ import annotations

import json
import os
import sys
from openai import OpenAI
from pydantic import BaseModel, ConfigDict, Field, ValidationError


class LLMResponse(BaseModel):
    """Expected shape of the model's JSON response."""

    model_config = ConfigDict(extra="forbid")

    answer: str = Field(min_length=1)
    confidence: float = Field(ge=0, le=1)
    sources: list[str] = Field(default_factory=list)


class InvalidLLMResponseError(ValueError):
    """Raised when an LLM response is malformed or fails schema validation."""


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
                    "Respond with only a valid JSON object matching this schema: "
                    '{"answer": string, "confidence": float (0-1), "sources": list[string]}. '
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


def parse_and_validate(raw_response: str) -> LLMResponse:
    """Parse raw JSON string and validate against the LLMResponse schema."""
    try:
        data = json.loads(raw_response)
    except json.JSONDecodeError as exc:
        raise InvalidLLMResponseError(f"Malformed JSON from LLM: {exc}") from exc

    try:
        return LLMResponse.model_validate(data)
    except ValidationError as exc:
        raise InvalidLLMResponseError(f"Schema validation failed: {exc}") from exc


def main() -> int:
    prompt = "Summarize the key benefit of strict JSON schema validation in AI agents."
    try:
        raw = call_llm(prompt)
        validated = parse_and_validate(raw)
        print(validated.model_dump_json(indent=2))
        return 0
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
