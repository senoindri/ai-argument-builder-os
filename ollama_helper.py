import requests

def get_arguments(topic):
    prompt = f"""
You are a debate assistant.

Give clear and concise arguments FOR and AGAINST the topic: "{topic}"

Rules:
- Give exactly 3 FOR points and 3 AGAINST points
- Each point must be 1 sentence only
- Be logical and realistic
- Do not repeat ideas

Format strictly like this:

FOR:
1. ...
2. ...
3. ...

AGAINST:
1. ...
2. ...
3. ...

dont use any * asterix signs in your response
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "gemma:2b",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]


def parse_output(text):
    try:
        parts = text.split("AGAINST:")
        for_part = parts[0].replace("FOR:", "").strip()
        against_part = parts[1].strip()

        for_points = [p.strip() for p in for_part.split("\n") if p.strip()]
        against_points = [p.strip() for p in against_part.split("\n") if p.strip()]

        return for_points, against_points
    except:
        return ["Error parsing FOR"], ["Error parsing AGAINST"]