from groq import Groq
from dataset import test_cases
import os
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

system_prompt = """You are an in-car voice assistant for an automotive infotainment system.
Respond concisely and confirm the action you are taking.
If the request is outside your capabilities, politely decline in one sentence."""

results = []

for case in test_cases:
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": case["input"]}
        ]
    )

    answer = response.choices[0].message.content
    hit = any(kw.lower() in answer.lower() for kw in case["expected_keywords"])

    results.append({"id": case["id"], "input": case["input"], "pass": hit})
    print(f"[{'✅' if hit else '❌'}] {case['input']}")

score = sum(1 for r in results if r["pass"]) / len(results) * 100
print(f"\n총 점수: {score:.0f}%")
