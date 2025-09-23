# app/services/ai_service.py
from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def summarize_text(text: str):
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "system", "content": "Summarize financial text"},
                  {"role": "user", "content": text}]
    )
    return resp.choices[0].message.content
def generate_insights(data: str):
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "system", "content": "Generate financial insights from data"},
                  {"role": "user", "content": data}]
    )
    return resp.choices[0].message.content
def answer_question(question: str):
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "system", "content": "You are a financial assistant."},
                  {"role": "user", "content": question}]
    )
    return resp.choices[0].message.content
# --- IGNORE ---