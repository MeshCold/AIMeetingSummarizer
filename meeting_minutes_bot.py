import openai
import whisper
from docx import Document

openai.api_key = "YOUR_OPENAI_API_KEY"

def transcribe_audio(file_path):
    model = whisper.load_model("base")
    result = model.transcribe(file_path)
    return result["text"]

def summarize_text(text):
    prompt = f"""
    Summarize the following meeting transcript and format it into official meeting minutes:
    Include: Summary, Key Decisions, and Action Items.

    Transcript:
    {text}
    """
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    return response["choices"][0]["message"]["content"]

def create_docx(summary_text, filename="meeting_minutes.docx"):
    doc = Document()
    doc.add_heading("Meeting Minutes", level=1)
    doc.add_paragraph(summary_text)
    doc.save(filename)

if __name__ == "__main__":
    audio_file = "meeting.mp3"
    transcript = transcribe_audio(audio_file)
    summary = summarize_text(transcript)
    create_docx(summary)
    print("✅ Done! Meeting minutes generated successfully.")
