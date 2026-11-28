# 🗡️ Raji — AI Game & Support Assistant

An interactive, multi-page AI game assistant and Discord-style player support portal built for ***Raji: An Ancient Epic*** (by Nodding Heads Games).

## ✨ Key Features

| Feature | Description |
| :--- | :--- |
| **💬 AI Chat Assistant** | Conversational answers to lore, weapons, puzzles, and troubleshooting questions |
| **🧠 TF-IDF + Groq RAG Pipeline** | Combines local TF-IDF & cosine similarity retrieval with Groq LLM generation |
| **📴 Offline Fallback** | Returns top knowledge base matches even when the Groq API is unavailable |
| **🎫 Discord-Style Support System** | Dynamic *"What can we help you with?"* request form, `RAJI-XXXX` ticket IDs, attachments, player activity tracker, threaded replies, and Admin Triage Queue |
| **🔗 1-Click Chat-to-Ticket Escalation** | Players can escalate unanswered chat queries directly into a pre-filled support ticket |
| **📚 Knowledge Base Management** | Admins can upload `.txt`, `.pdf`, and `.docx` guides and rebuild the TF-IDF index |
| **🔎 Semantic Search** | Direct TF-IDF search with configurable top-K results and similarity thresholds |
| **📊 Admin Analytics** | Tracks AI query volume, KB match rate, LLM vs. fallback usage, and ticket metrics |
| **🎤 Voice Support** | Browser microphone input (`SpeechRecognition`) and Text-to-Speech (`gTTS`) |
| **🎨 Dark & Light Themes** | Custom *Raji*-inspired Dark and Light mode toggle |
| **🔐 Role-Based Access** | Guest/Player mode and Admin login for KB management, Analytics, and Ticket Triage |

---

## 🛠️ Tech Stack

- **Frontend / Framework:** Python, Streamlit
- **NLP & Retrieval:** Scikit-learn (`TfidfVectorizer`, `cosine_similarity`), Pickle
- **LLM:** Groq API (`openai/gpt-oss-20b`)
- **Document Parsing:** `pypdf`, `python-docx`
- **Voice:** `SpeechRecognition`, `gTTS`
- **Storage & Analytics:** Local JSON (`tickets.json`, `query_logs.json`), Pandas

---

## 📂 Project Structure

```text
raji-support-assistant/
├── Home.py
├── README.md
├── requirements.txt
├── .gitignore
├── .streamlit/
│   └── secrets.toml          # Excluded from Git
├── core/
│   ├── auth.py               # Guest/Admin login & sidebar
│   ├── rag.py                # TF-IDF indexing, retrieval & Groq LLM
│   ├── storage.py            # JSON persistence for tickets & analytics
│   ├── theme.py              # Dark/Light theme CSS
│   └── voice.py              # Speech-to-Text & Text-to-Speech
├── data/
│   ├── knowledge_base/       # Uploaded TXT/PDF/DOCX guides
│   ├── uploads/tickets/      # Player ticket attachments
│   └── store/                # tickets.json, query_logs.json, rag_index.pkl
└── pages/
    ├── 1_Chat.py
    ├── 2_Knowledge_Base.py
    ├── 3_Semantic_Search.py
    ├── 4_Analytics.py
    └── 5_Contact_Support.py