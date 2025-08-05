# summarizer/insight.py

from openai import OpenAI
import os

# ✅ Create OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_summary(df):
    text_blob = "\n".join(df['title'].tolist())[:3000]

    prompt = f"Summarize and give key insights from the following article titles:\n{text_blob}"

    try:
        # ✅ Use `client`, not `openai`
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a helpful summarizer."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error generating summary: {e}"
