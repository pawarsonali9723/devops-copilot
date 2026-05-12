from groq import Groq
import os

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def parse_logs(log_text: str) -> dict:
    prompt = f"""You are a DevOps log analysis expert.
Analyze the following logs and extract:
1. Error types found
2. Timestamps of critical events
3. Affected services
4. Severity level (LOW/MEDIUM/HIGH/CRITICAL)

Logs:
{log_text}

Respond in a clear structured format."""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500
    )
    
    return {
        "agent": "Log Parser Agent",
        "analysis": response.choices[0].message.content
    }