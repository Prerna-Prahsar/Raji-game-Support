import re
import streamlit as st
from groq import Groq
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

TICKET_TRIGGERS = ["crash", "error", "bug", "not working", "freeze", "lag", "issue", "stuck"]

DEVICE_PATTERNS = [
    re.compile(r"windows\s?\d+"),
    re.compile(r"rtx\s?\d+"),
    re.compile(r"gtx\s?\d+"),
    re.compile(r"\d+\s?gb\s?ram"),
    re.compile(r"intel\s?i\d"),
    re.compile(r"ryzen\s?\d"),
    re.compile(r"\blaptop\b"),
    re.compile(r"\bpc\b"),
    re.compile(r"\bps[45]\b"),
    re.compile(r"\bxbox\b"),
    re.compile(r"\bswitch\b"),
]


def should_auto_create_ticket(text: str) -> bool:
    t = text.lower()
    return any(word in t for word in TICKET_TRIGGERS)


def fast_classify_ticket(text: str) -> tuple[str, str]:
    t = text.lower()
    if any(w in t for w in ["crash", "error", "bug", "freeze"]):
        return "Bug Report", "High"
    if any(w in t for w in ["lag", "slow", "fps", "stutter"]):
        return "Performance", "Medium"
    if any(w in t for w in ["how", "unlock", "play", "defeat", "puzzle"]):
        return "Gameplay", "Low"
    if any(w in t for w in ["login", "account", "payment", "purchase"]):
        return "Account", "High"
    return "General", "Medium"


def extract_device_info(text: str) -> str:
    t = text.lower()
    matches = []
    for pattern in DEVICE_PATTERNS:
        matches.extend(pattern.findall(t))
    return ", ".join(sorted(set(matches))) if matches else "Not provided"


def find_similar_ticket(text: str, existing_tickets: list[dict]) -> str:
    past_texts = [
        f"{t.get('ticket_id', '')}: {t.get('description', '')}"
        for t in existing_tickets
        if t.get("description")
    ]
    if not past_texts:
        return "None"

    try:
        vectorizer = TfidfVectorizer(stop_words="english")
        matrix = vectorizer.fit_transform(past_texts + [text])
        sims = cosine_similarity(matrix[-1], matrix[:-1]).flatten()
        best_idx = sims.argmax()
        if sims[best_idx] >= 0.20:
            return past_texts[best_idx][:200]
    except Exception:
        pass
    return "None"


def generate_ai_solution(issue: str, similar_issue: str) -> tuple[str, str]:
    api_key = st.secrets.get("GROQ_API_KEY", "")
    if not api_key:
        return "Restart the game and verify game files.", "0.50"

    prompt = f"""You are a game technical support expert for Raji: An Ancient Epic.

Issue:
{issue}

Similar Past Issue:
{similar_issue}

Provide:
1. A short possible fix (2-3 lines).
2. A confidence score between 0.30 and 0.95.

Format strictly as:
FIX: ...
CONFIDENCE: 0.xx
"""
    try:
        client = Groq(api_key=api_key)
        res = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            temperature=0.2,
            messages=[{"role": "user", "content": prompt}],
        )
        result = res.choices[0].message.content or ""
        fix_match = re.search(r"FIX:(.*)", result, re.IGNORECASE)
        conf_match = re.search(r"CONFIDENCE:\s*([0-9.]+)", result, re.IGNORECASE)

        fix = fix_match.group(1).strip() if fix_match else "Restart the game and verify game files."
        confidence = conf_match.group(1).strip() if conf_match else "0.55"
        return fix, confidence
    except Exception:
        return "Restart the game and update your GPU drivers.", "0.50"