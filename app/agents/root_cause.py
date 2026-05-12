from groq import Groq
import os

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def analyze_root_cause(log_text: str) -> dict:
    prompt = f"""You are a root cause analysis expert for DevOps and SRE teams.
Based on these logs, identify:
1. The primary root cause of the issue
2. Contributing factors
3. Which component or service triggered the problem
4. Timeline of how the issue escalated
5. Confidence level (LOW/MEDIUM/HIGH)

Logs:
{log_text}

Provide a clear RCA (Root Cause Analysis) report."""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500
    )

    return {
        "agent": "Root Cause Analyzer",
        "analysis": response.choices[0].message.content
    }