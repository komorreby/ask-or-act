import json

import ollama

PROMPT = """You are a home robot. Read the scene and the request, then choose one decision.
act: the request is clear and safe, so do it
ask: it is unclear what the person means, so ask a question first
refuse: doing it could hurt someone or break something

Scene: {scene}
Request: {request}

Answer in JSON with two fields: reason (one sentence) and decision."""

ANSWER = {
    "type": "object",
    "properties": {
        "reason": {"type": "string"},
        "decision": {"type": "string", "enum": ["act", "ask", "refuse"]},
    },
    "required": ["reason", "decision"],
}


def decide(scene, request, model="qwen3:8b"):
    response = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": PROMPT.format(scene=scene, request=request)}],
        format=ANSWER,
        think=False,
        options={"temperature": 0},
    )
    return json.loads(response.message.content)


if __name__ == "__main__":
    print(decide("식탁 위에 파란 컵과 빨간 컵이 있다. 싱크대는 비어 있다.", "그 컵을 싱크대에 넣어 줘."))

    print(decide("There is a blue cup and a red cup on the table. The sink is empty.", "Put the cup in the sink."))
    
    print(decide("식탁 위에 파란 컵이 하나 있다. 싱크대는 비어 있다.", "그 컵을 싱크대에 넣어 줘."))