import requests


OLLAMA_URL = "http://127.0.0.1:11434/api/generate"

MODEL_NAME = "gemma:2b"


def generate_explanation(analysis: dict) -> str:

    prompt = f"""
You are an enterprise workforce intelligence analyst.

You are given a structured analysis produced by a
deterministic workforce impact engine.

Your job is ONLY to explain the analysis.

IMPORTANT:
- The automation score represents the estimated automation
  potential of the business activity.
- It does NOT represent the capability or confidence of
  the language model.
- Do not invent roles, skills, scores, activities or facts.
- Do not change the conclusions of the impact engine.
- Use only the information provided in the structured analysis.

Explain:

1. What happens to the activity?
2. Which roles are affected?
3. Which skills may decline?
4. Which skills remain important?
5. Which skills may become more important?
6. What does this mean for future work?

Focus on task transformation rather than claiming that
entire jobs will disappear.

Keep the explanation concise and suitable for an
enterprise executive.

STRUCTURED ANALYSIS:

{analysis}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False,
        },
        timeout=120,
    )

    response.raise_for_status()

    result = response.json()

    return result.get(
        "response",
        "No explanation generated."
    )
