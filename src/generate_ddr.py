from src.utils import ask_gpt

def generate_ddr(merged_data, prompt_template):
    prompt = prompt_template.replace("{data}", merged_data)
    return ask_gpt(prompt)