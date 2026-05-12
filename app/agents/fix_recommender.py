from groq import Groq
import os

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def recommend_fixes(log_text: str) -> dict:
    prompt = f"""You are a senior DevOps engineer and SRE expert.
Based on these logs, provide:
1. Immediate fix (what to do right now)
2. Short-term fix (next 24 hours)
3. Long-term fix (permanent solution)
4. Prevention steps (avoid recurrence)
5. Priority level (P1/P2/P3)

Logs:
{log_text}

Give actionable, specific commands or steps where possible."""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=600
    )

    return {
        "agent": "Fix Recommendation Agent",
        "analysis": response.choices[0].message.content
    }