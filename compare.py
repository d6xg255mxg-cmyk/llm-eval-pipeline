from groq import Groq
from dataset import test_cases
import csv
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

system_prompt = """You are an in-car voice assistant for an automotive infotainment system.
Respond concisely and confirm the action you are taking.
If the request is outside your capabilities, politely decline in one sentence."""

def evaluate(cases, use_system_prompt):
    results = []
    for case in cases:
        messages = []
        if use_system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": case["input"]})

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=messages
        )

        answer = response.choices[0].message.content
        hit = any(kw.lower() in answer.lower() for kw in case["expected_keywords"])

        results.append({
            "id": case["id"],
            "input": case["input"],
            "expected_action": case["expected_action"],
            "system_prompt": use_system_prompt,
            "llm_response": answer,
            "pass": hit
        })
    return results

print("=== system_prompt 없음 ===")
results_no_prompt = evaluate(test_cases, use_system_prompt=False)
for r in results_no_prompt:
    print(f"[{'✅' if r['pass'] else '❌'}] {r['input']}")

print("\n=== system_prompt 있음 ===")
results_with_prompt = evaluate(test_cases, use_system_prompt=True)
for r in results_with_prompt:
    print(f"[{'✅' if r['pass'] else '❌'}] {r['input']}")

score_no = sum(1 for r in results_no_prompt if r["pass"]) / len(test_cases) * 100
score_with = sum(1 for r in results_with_prompt if r["pass"]) / len(test_cases) * 100
print(f"\n점수 비교:")
print(f"system_prompt 없음: {score_no:.0f}%")
print(f"system_prompt 있음: {score_with:.0f}%")

all_results = results_no_prompt + results_with_prompt
filename = f"eval_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
with open(filename, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=all_results[0].keys())
    writer.writeheader()
    writer.writerows(all_results)

print(f"\n결과 저장됨: {filename}")
