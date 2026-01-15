# Synthetic RAG Data Generator

A tool for generating synthetic data to train and evaluate Retrieval-Augmented Generation (RAG) systems using large language models.

## Features

- Generate synthetic question-answer pairs
- Create diverse document collections
- Interactive Gradio web interface
- Support for various LLM models with quantization
- Export data in JSON format

## Installation

1. Clone this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the Gradio application:
```bash
python app.py
```

This will launch a web interface where you can:
- Configure generation parameters
- Generate synthetic Q&A pairs
- Create document corpora
- Download generated data

## Project Structure

- `app.py`: Gradio web interface
- `generator.py`: Core LLM generation logic
- `prompts.py`: Prompt templates for different generation tasks
- `model_loader.py`: Model loading and quantization utilities
- `utils.py`: Helper functions for data processing and validation

## Requirements

- Python 3.8+
- CUDA-compatible GPU (recommended for faster generation)
- Sufficient RAM for model loading (4GB+ for smaller models, 16GB+ for larger ones)

## Troubleshooting

- If you encounter CUDA out of memory errors, try using a smaller model or reducing batch size
- For quantization issues, ensure bitsandbytes is properly installed
- Check the console output for detailed error messages