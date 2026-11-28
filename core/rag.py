import pickle
from pathlib import Path
import streamlit as st
from pypdf import PdfReader
from docx import Document
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from groq import Groq

KB_DIR = Path("data/knowledge_base")
INDEX_FILE = Path("data/store/rag_index.pkl")


def extract_text_from_file(file_path: Path) -> str:
    ext = file_path.suffix.lower()
    if ext == ".txt":
        return file_path.read_text(encoding="utf-8", errors="ignore")
    elif ext == ".pdf":
        reader = PdfReader(str(file_path))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    elif ext == ".docx":
        doc = Document(str(file_path))
        return "\n".join(p.text for p in doc.paragraphs if p.text.strip())
    return ""


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 80) -> list[str]:
    words = text.split()
    chunks = []
    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end]).strip()
        if chunk:
            chunks.append(chunk)
        start += chunk_size - overlap
    return chunks


def build_index() -> int:
    KB_DIR.mkdir(parents=True, exist_ok=True)
    INDEX_FILE.parent.mkdir(parents=True, exist_ok=True)

    chunks = []
    sources = []

    for file_path in sorted(KB_DIR.iterdir()):
        if file_path.is_file() and file_path.suffix.lower() in {".txt", ".pdf", ".docx"}:
            raw_text = extract_text_from_file(file_path)
            file_chunks = chunk_text(raw_text)
            chunks.extend(file_chunks)
            sources.extend([file_path.name] * len(file_chunks))

    if not chunks:
        return 0

    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(chunks)

    with open(INDEX_FILE, "wb") as f:
        pickle.dump(
            {"vectorizer": vectorizer, "matrix": matrix, "chunks": chunks, "sources": sources},
            f,
        )
    return len(chunks)


def load_index():
    if not INDEX_FILE.exists():
        count = build_index()
        if count == 0:
            return None
    with open(INDEX_FILE, "rb") as f:
        return pickle.load(f)


def retrieve(query: str, top_k: int = 3, threshold: float = 0.12) -> list[dict]:
    index = load_index()
    if not index:
        return []

    query_vec = index["vectorizer"].transform([query])
    scores = cosine_similarity(query_vec, index["matrix"]).flatten()
    top_indices = scores.argsort()[::-1][:top_k]

    results = []
    for idx in top_indices:
        score = float(scores[idx])
        if score >= threshold:
            results.append({
                "text": index["chunks"][idx],
                "source": index["sources"][idx],
                "score": score,
            })
    return results


def generate_answer(query: str, top_k: int = 3, threshold: float = 0.12) -> dict:
    matches = retrieve(query, top_k=top_k, threshold=threshold)

    if not matches:
        return {
            "answer": (
                "I couldn't find enough information about that in the *Raji: An Ancient Epic* "
                "knowledge base. Try rephrasing your question or open a support ticket."
            ),
            "matches": [],
            "used_llm": False,
            "top_score": 0.0,
        }

    top_score = matches[0]["score"]
    context = "\n\n".join(f"[{m['source']}] {m['text']}" for m in matches)

    api_key = st.secrets.get("GROQ_API_KEY", "")
    if not api_key or api_key == "paste_your_groq_key_here":
        return {
            "answer": f"**Offline Fallback (Knowledge Base Match):**\n\n{matches[0]['text']}",
            "matches": matches,
            "used_llm": False,
            "top_score": top_score,
        }

    try:
        client = Groq(api_key=api_key)
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are the official AI Game & Support Assistant for 'Raji: An Ancient Epic' "
                        "by Nodding Heads Games. Answer concisely using ONLY the provided context. "
                        "If the context does not contain the answer, say so clearly."
                    ),
                },
                {
                    "role": "user",
                    "content": f"Context:\n{context}\n\nPlayer Question: {query}",
                },
            ],
            temperature=0.3,
            max_tokens=400,
        )
        return {
            "answer": response.choices[0].message.content,
            "matches": matches,
            "used_llm": True,
            "top_score": top_score,
        }
    except Exception as e:
        return {
            "answer": f"**Offline Fallback (Groq error: `{e}`):**\n\n{matches[0]['text']}",
            "matches": matches,
            "used_llm": False,
            "top_score": top_score,
        }