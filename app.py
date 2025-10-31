import streamlit as st
from transformers import pipeline
import whisper
from docx import Document
import tempfile
import os
import time

st.set_page_config(page_title="AI Meeting Minutes Generator", page_icon="??", layout="centered")

summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def transcribe_audio(file_path):
    model = whisper.load_model("base")
    result = model.transcribe(file_path)
    return result["text"]

def summarize_text(text):
    max_chunk = 1000
    text_chunks = [text[i:i+max_chunk] for i in range(0, len(text), max_chunk)]
    summaries = [summarizer(chunk, max_length=200, min_length=50, do_sample=False)[0]['summary_text'] for chunk in text_chunks]
    return "\n".join(summaries)

def create_docx(summary_text):
    doc = Document()
    doc.add_heading("Meeting Minutes", level=1)
    doc.add_paragraph(summary_text)
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".docx")
    doc.save(temp_file.name)
    return temp_file.name

st.markdown(
    """
    <style>
    .stApp {
        background-color: #0e1117;
        color: #fafafa;
        text-align: center;
    }
    .css-1v3fvcr, .stTextInput, .stFileUploader {
        text-align: center;
    }
    .download-btn {
        background-color: #4CAF50;
        color: white;
        font-size: 16px;
        border-radius: 8px;
        padding: 0.6em 1.2em;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown("## AI Meeting Minutes Generator")
st.write("Upload your meeting recording to automatically generate summarized and formatted meeting minutes.")

st.markdown("<p style='font-size:18px;'>&#127911; Upload an audio file</p>", unsafe_allow_html=True)
audio_file = st.file_uploader("", type=["mp3", "wav", "m4a"])

progress_placeholder = st.empty()

if audio_file is not None:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as temp_audio:
        temp_audio.write(audio_file.read())
        temp_audio.flush()
        temp_audio_path = temp_audio.name

    progress_bar = st.progress(0)
    status_text = st.empty()

    status_text.text("Processing audio...")
    time.sleep(0.5)
    progress_bar.progress(25)
    text = transcribe_audio(temp_audio_path)

    status_text.text("Transcription complete.")
    time.sleep(0.5)
    progress_bar.progress(50)

    status_text.text("Summarizing text locally...")
    summary = summarize_text(text)

    status_text.text("Summary complete.")
    progress_bar.progress(100)

    doc_path = create_docx(summary)
    with open(doc_path, "rb") as f:
        st.download_button("Download Meeting Minutes", f, file_name="meeting_minutes.docx", type="primary")

    st.success("All done! You can now download your meeting minutes.")

    if st.button("Clear Session"):
        st.cache_data.clear()
        st.rerun()

    os.remove(doc_path)
