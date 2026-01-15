def rag_prompt(domain, num_samples):
    return f"""
You are a synthetic data generator for training RAG systems.

Generate {num_samples} examples.

Each example MUST be a JSON object with:
- context: a realistic paragraph from {domain}
- question: a question answerable ONLY from the context
- answer: the correct answer

Rules:
- Output ONLY valid JSON
- Return a JSON array
- Do NOT add explanations
"""
