# AI Meeting Minutes Generator

A smart web app that automatically transcribes and summarizes meeting recordings into professional meeting minutes — all processed locally, with no API keys or online dependencies.

---

## Features
- Upload meeting audio files (MP3, WAV, or M4A)
- Converts speech to text using [OpenAI Whisper](https://github.com/openai/whisper)
- Summarizes content using [Facebook BART Large CNN](https://huggingface.co/facebook/bart-large-cnn)
- Generates downloadable meeting minutes (Word document)
- Clean dark-themed interface built with Streamlit
- Includes a “Clear Session” button and progress bar

---

## Tech Stack
- Language: Python  
- Framework: Streamlit  
- AI Models: Whisper (speech-to-text), BART (summarization)  
- Libraries: transformers, torch, python-docx, streamlit

---

## How to Run Locally

### 1. Clone the repository
```bash
git clone 
cd ai-meeting-minutes

### 2. Install dependencies
pip install -r requirements.txt

### 3. Run the app
streamlit run app.py
Then open http://localhost:8501 in your browser

### Requirements
streamlit
openai-whisper
python-docx
transformers
sentencepiece
torch
