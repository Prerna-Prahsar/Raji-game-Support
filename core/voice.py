import io
import speech_recognition as sr
from gtts import gTTS


def text_to_speech(text: str, lang: str = "en") -> bytes | None:
    if not text.strip():
        return None
    try:
        tts = gTTS(text=text, lang=lang)
        audio_buffer = io.BytesIO()
        tts.write_to_fp(audio_buffer)
        audio_buffer.seek(0)
        return audio_buffer.read()
    except Exception:
        return None


def speech_to_text(audio_bytes: bytes, lang: str = "en-US") -> str:
    recognizer = sr.Recognizer()
    try:
        with sr.AudioFile(io.BytesIO(audio_bytes)) as source:
            audio_data = recognizer.record(source)
        return recognizer.recognize_google(audio_data, language=lang)
    except Exception:
        return ""