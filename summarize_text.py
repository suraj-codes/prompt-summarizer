import ollama

def summarize_text(text, model="deepseek-r1:8b", max_tokens=150, temperature=0.7, summary_format="concise"):
    prompt = f"Summarize the following article in a {summary_format} format:\n\n{text}"

    response = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        options={
            "temperature": temperature,
            "max_tokens": max_tokens
        }
    )

    summary = response['message']['content'].strip()
    return summary
