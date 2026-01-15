from prompts import rag_prompt
from utils import safe_json_parse

def generate_rag_data(model, tokenizer, domain, num_samples):
    prompt = rag_prompt(domain, num_samples)

    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)

    output = model.generate(
        **inputs,
        max_new_tokens=1024,
        temperature=0.7,
        do_sample=True
    )

    text = tokenizer.decode(output[0], skip_special_tokens=True)

    return safe_json_parse(text)
