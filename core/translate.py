from deep_translator import GoogleTranslator

SUPPORTED_LANGUAGES = {
    "English": "en",
    "Hindi (हिन्दी)": "hi",
    "Bengali (বাংলা)": "bn",
    "Tamil (தமிழ்)": "ta",
    "Telugu (తెలుగు)": "te",
    "Spanish (Español)": "es",
    "French (Français)": "fr",
}


def translate_text(text: str, target_lang: str = "en", source_lang: str = "auto") -> str:
    if not text.strip() or target_lang == source_lang:
        return text
    try:
        return GoogleTranslator(source=source_lang, target=target_lang).translate(text)
    except Exception:
        # Return original text if offline or translation fails
        return text