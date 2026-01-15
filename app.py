import gradio as gr
from model_loader import load_model
from generator import generate_rag_data

MODEL_NAME = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"

model, tokenizer = load_model(MODEL_NAME)

def run(domain, samples):
    return generate_rag_data(model, tokenizer, domain, samples)

with gr.Blocks() as demo:
    gr.Markdown("# 📚 Synthetic RAG Dataset Generator")

    domain = gr.Textbox(
        label="Domain",
        value="Company HR Policies"
    )

    samples = gr.Slider(
        minimum=3,
        maximum=20,
        value=5,
        step=1,
        label="Number of Samples"
    )

    output = gr.JSON(label="Generated Dataset")

    btn = gr.Button("Generate Dataset")
    btn.click(run, inputs=[domain, samples], outputs=output)

demo.launch()
