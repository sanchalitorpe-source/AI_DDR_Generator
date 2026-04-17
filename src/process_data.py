from src.utils import ask_gpt

def extract_structured_data(text, prompt_template):
    chunks = [text[i:i+3000] for i in range(0, len(text), 3000)]
    results = []

    for chunk in chunks:
        prompt = prompt_template.replace("{input}", chunk)
        result = ask_gpt(prompt)
        results.append(result)

    return "\n".join(results)

def merge_data(inspection_data, thermal_data, prompt_template):
    prompt = prompt_template.replace("{inspection}", inspection_data)\
                            .replace("{thermal}", thermal_data)
    return ask_gpt(prompt)