import ollama

def ask_gpt(prompt):
    response = ollama.chat(
        model='llama3:instruct',
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response['message']['content']