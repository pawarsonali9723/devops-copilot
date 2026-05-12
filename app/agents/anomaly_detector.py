from groq import Groq
import os

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def detect_anomalies(log_text: str) -> dict:
    prompt = f"""You are an anomaly detection expert for DevOps systems.
Analyze these logs and identify:
1. Unusual patterns or spikes
2. Repeated failures or errors
3. Memory/CPU anomalies
4. Network or timeout issues
5. Anomaly score (0-100)

Logs:
{log_text}

Be specific about what is abnormal and why."""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500
    )

    return {
        "agent": "Anomaly Detection Agent",
        "analysis": response.choices[0].message.content
    }