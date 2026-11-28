import json
from datetime import datetime
from pathlib import Path

TICKETS_FILE = Path("data/store/tickets.json")
QUERY_LOGS_FILE = Path("data/store/query_logs.json")
FEEDBACK_FILE = Path("data/store/feedback.json")
TICKET_UPLOADS_DIR = Path("data/uploads/tickets")


def _ensure_storage():
    TICKETS_FILE.parent.mkdir(parents=True, exist_ok=True)
    TICKET_UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
    if not TICKETS_FILE.exists():
        TICKETS_FILE.write_text("[]", encoding="utf-8")
    if not QUERY_LOGS_FILE.exists():
        QUERY_LOGS_FILE.write_text("[]", encoding="utf-8")
    if not FEEDBACK_FILE.exists():
        FEEDBACK_FILE.write_text("[]", encoding="utf-8")


# ---------------- TICKETS ----------------

def load_tickets() -> list[dict]:
    _ensure_storage()
    return json.loads(TICKETS_FILE.read_text(encoding="utf-8"))


def save_tickets(tickets: list[dict]) -> None:
    _ensure_storage()
    TICKETS_FILE.write_text(json.dumps(tickets, indent=2), encoding="utf-8")


def create_ticket(
    user_email: str,
    category: str,
    subject: str,
    description: str,
    extra_fields: dict,
    priority: str = "Medium",
    uploaded_files=None,
    device: str = "Not provided",
    ai_suggestion: str = "",
    confidence: str = "",
    similar_ticket: str = "None",
) -> dict:
    tickets = load_tickets()
    ticket_id = f"RAJI-{1001 + len(tickets)}"
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    saved_attachments = []
    if uploaded_files:
        folder = TICKET_UPLOADS_DIR / ticket_id
        folder.mkdir(parents=True, exist_ok=True)
        for file in uploaded_files:
            file_path = folder / file.name
            file_path.write_bytes(file.getvalue())
            saved_attachments.append(str(file_path))

    new_ticket = {
        "ticket_id": ticket_id,
        "user_email": user_email.strip().lower(),
        "category": category,
        "subject": subject.strip(),
        "description": description.strip(),
        "extra_fields": extra_fields,
        "priority": priority,
        "status": "Open",
        "attachments": saved_attachments,
        "created_at": now,
        "updated_at": now,
        "device": device,
        "ai_suggestion": ai_suggestion,
        "confidence": confidence,
        "similar_ticket": similar_ticket,
        "messages": [
            {
                "sender": user_email.strip().lower(),
                "role": "player",
                "text": description.strip(),
                "timestamp": now,
            }
        ],
    }

    tickets.append(new_ticket)
    save_tickets(tickets)
    return new_ticket


def add_ticket_reply(
    ticket_id: str,
    sender: str,
    role: str,
    text: str,
    new_status: str | None = None,
) -> bool:
    tickets = load_tickets()
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    for t in tickets:
        if t["ticket_id"] == ticket_id:
            t["messages"].append({
                "sender": sender,
                "role": role,
                "text": text.strip(),
                "timestamp": now,
            })
            if new_status:
                t["status"] = new_status
            t["updated_at"] = now
            save_tickets(tickets)
            return True
    return False


# ---------------- ANALYTICS LOGS ----------------

def log_query(query: str, matched: bool, score: float, used_llm: bool, language: str = "en") -> None:
    _ensure_storage()
    logs = json.loads(QUERY_LOGS_FILE.read_text(encoding="utf-8"))
    logs.append({
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "query": query,
        "matched": matched,
        "score": round(score, 4),
        "used_llm": used_llm,
        "language": language,
    })
    QUERY_LOGS_FILE.write_text(json.dumps(logs, indent=2), encoding="utf-8")


def load_query_logs() -> list[dict]:
    _ensure_storage()
    return json.loads(QUERY_LOGS_FILE.read_text(encoding="utf-8"))


# ---------------- FEEDBACK ----------------

def load_feedback() -> list[dict]:
    _ensure_storage()
    try:
        return json.loads(FEEDBACK_FILE.read_text(encoding="utf-8"))
    except Exception:
        return []


def save_feedback(query: str, answer: str, rating: str, comment: str = "") -> None:
    _ensure_storage()
    data = load_feedback()
    data.append({
        "query": query,
        "answer": answer[:250],
        "rating": rating,
        "comment": comment.strip(),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    })
    FEEDBACK_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")