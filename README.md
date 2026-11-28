# 🗡️ Raji — AI Game & Support Assistant

An intelligent, interactive game knowledge and Discord-style player support assistant for ***Raji: An Ancient Epic***.

---

## 📌 Overview

**Raji — AI Game & Support Assistant** is a multi-page AI chatbot and player support portal developed for the action-adventure video game ***Raji: An Ancient Epic*** by Nodding Heads Games.

The application helps players explore game lore, characters, weapons, powers, puzzles, and troubleshooting steps through a conversational interface, while also providing a structured ticket system for unresolved issues.

Built using **Python** and **Streamlit**, the system combines local Natural Language Processing (NLP) and information retrieval (**TF-IDF** + **Cosine Similarity**) with fast **Groq LLM (`llama-3.1-8b-instant`)** generation. An offline-friendly retrieval fallback ensures basic question-answering remains available even if the external LLM API is unreachable.

---

## ✨ Key Features

| Feature | Description |
| :--- | :--- |
| **💬 AI Chat Assistant** | Conversational answers to lore, weapons, puzzles, and troubleshooting questions |
| **🧠 TF-IDF + Groq RAG Pipeline** | Combines local knowledge retrieval with Groq LLM (`llama-3.1-8b-instant`) generation |
| **🎤 Built-In Voice & TTS** | Native microphone input inside the chat bar (`SpeechRecognition`) and optional Text-to-Speech (`gTTS`) |
| **👍 User Feedback Loop** | Per-message 👍 / 👎 feedback buttons logged locally to track answer quality |
| **🎫 Discord-Style Support System** | Dynamic *"What can we help you with?"* form, `RAJI-XXXX` ticket IDs, attachments, threaded replies, and Admin Triage Queue |
| **🔗 1-Click Chat-to-Ticket Escalation** | Players can escalate unhelpful AI replies directly into a pre-filled support ticket |
| **🔎 Semantic Knowledge Search** | Direct TF-IDF and cosine similarity search with configurable top-K results |
| **📚 Knowledge Base Management** | Admins can upload `.txt`, `.pdf`, and `.docx` guides and rebuild the search index |
| **📊 Admin Analytics Dashboard** | Monitors query volume, KB match rate, LLM vs. fallback usage, feedback score, and ticket metrics |
| **🎨 Theme Customization** | Custom *Raji*-inspired Dark and Light mode switcher |
| **🔐 Role-Based Access** | Guest/Player mode and Admin login for KB management, Analytics, and Ticket Triage |
| **📴 Local Fallback** | Retrieval-based responses when the Groq API is unavailable |

---

## 🛠️ Technology Stack

| Technology | Purpose |
| :--- | :--- |
| **Python** | Core programming language |
| **Streamlit** | Interactive multi-page web application and UI |
| **Scikit-learn** | NLP, TF-IDF vectorization, and cosine similarity scoring |
| **Groq API (`llama-3.1-8b-instant`)** | Low-latency LLM response generation |
| **PyPDF & Python-docx** | PDF and DOCX document text extraction |
| **SpeechRecognition & gTTS** | Voice-to-text input and text-to-speech playback |
| **Pandas** | Analytics data processing and dashboard metrics |
| **JSON & Pickle** | Local storage (`tickets.json`, `query_logs.json`, `feedback.json`) and TF-IDF index serialization |
| **HTML & CSS** | Custom Dark/Light theme styling |

---

## 🧠 System Architecture

The application follows a retrieval-augmented generation (RAG) workflow:

1. The user submits a game-related question via text or voice.
2. The system preprocesses the query and vectorizes it using **TF-IDF**.
3. **Cosine similarity** compares the query against indexed knowledge base chunks.
4. Top matching chunks are evaluated against a relevance threshold.
5. Relevant context is passed to the **Groq LLM** with *Raji*-specific instructions.
6. The generated response is displayed with optional TTS playback, 👍/👎 feedback, and 1-click ticket escalation.
7. If Groq is unavailable or no match is found, the system returns a local fallback response.

### Architecture Diagram

```text
                 USER (Text / Voice)
                          |
                          v
                 STREAMLIT INTERFACE
                          |
                          v
                  QUERY PROCESSING
                          |
                          v
                 TF-IDF VECTORIZER
                          |
                          v
                 COSINE SIMILARITY
                          |
                          v
                KNOWLEDGE RETRIEVAL
                          |
                          v
                RELEVANCE EVALUATION
                          |
                    +-----+-----+
                    |           |
                 Relevant    No Match / Offline
                    |           |
                    v           v
              RETRIEVED       LOCAL
               CONTEXT       FALLBACK
                    |           |
                    v           |
              GROQ LLM API      |
           (llama-3.1-8b-instant)
                    |           |
                    +-----+-----+
                          |
                          v
              GENERATED RESPONSE + TTS
                          |
              +-----------+-----------+
              |                       |
         👍/👎 Feedback       🎫 Escalate to Ticket
         (feedback.json)         (tickets.json)
```

---

## 📂 Project Structure

```text
Raji-game-Support/
│
├── Home.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── .streamlit/
│   └── secrets.toml              # Excluded from Git
│
├── core/
│   ├── auth.py                   # Guest/Admin login & sidebar navigation
│   ├── rag.py                    # TF-IDF indexing, retrieval, Groq LLM & fallback
│   ├── storage.py                # JSON persistence for tickets, logs & feedback
│   ├── theme.py                  # Dark & Light theme CSS switcher
│   └── voice.py                  # Speech-to-Text & Text-to-Speech utilities
│
├── data/
│   ├── knowledge_base/           # Uploaded TXT/PDF/DOCX game guides
│   ├── uploads/tickets/          # Player ticket attachments
│   └── store/                    # tickets.json, query_logs.json, feedback.json, rag_index.pkl
│
└── pages/
    ├── 1_Chat.py
    ├── 2_Knowledge_Base.py
    ├── 3_Semantic_Search.py
    ├── 4_Analytics.py
    └── 5_Contact_Support.py
```

---

## ⚙️ Installation and Setup

### Prerequisites
- Python 3.10 or later
- Git
- Groq API key

### 1. Clone the repository
```powershell
git clone https://github.com/Prerna-Prahsar/Raji-game-Support.git
cd Raji-game-Support
```

### 2. Create and activate a virtual environment
```powershell
python -m venv venv
```
- **Windows PowerShell:** `.\venv\Scripts\Activate.ps1`
- **Windows CMD:** `venv\Scripts\activate.bat`
- **Mac/Linux:** `source venv/bin/activate`

### 3. Install dependencies
```powershell
pip install -r requirements.txt
```

### 4. Configure the Groq API key
Create `.streamlit/secrets.toml` in the project root:
```toml
GROQ_API_KEY = "your_groq_api_key_here"
```
> **Security Note:** Never commit `.streamlit/secrets.toml` to GitHub. Keep it listed in `.gitignore`.

### 5. Run the application
```powershell
streamlit run Home.py
```
Open `http://localhost:8501` in your browser.

---

## 🔍 Core Application Modules

| Module | Responsibility |
| :--- | :--- |
| `Home.py` | Main entry point and landing overview |
| `core/rag.py` | TF-IDF indexing, retrieval, Groq API integration, and offline fallback |
| `core/auth.py` | Role-based authentication (Guest/Player vs. Admin) and sidebar |
| `core/storage.py` | Local JSON persistence for tickets, query analytics, and user feedback |
| `core/theme.py` | Dark and Light mode CSS customization |
| `core/voice.py` | Speech-to-Text (`SpeechRecognition`) and Text-to-Speech (`gTTS`) |

---

## 🎯 Project Objectives

- Develop an intelligent, domain-specific AI assistant for *Raji: An Ancient Epic*.
- Apply NLP and information retrieval (TF-IDF + Cosine Similarity) to ground LLM responses in verified game guides.
- Provide seamless escalation from AI chat to a Discord-style player support ticket system.
- Enable administrators to manage knowledge documents, triage tickets, and monitor performance analytics.
- Capture per-response user feedback and support voice accessibility.
- Maintain offline-friendly fallback functionality when external APIs are unavailable.

---

## ⚠️ Limitations

- Answer accuracy depends on the coverage and quality of uploaded knowledge base documents.
- TF-IDF relies on lexical matching and may miss some deep semantic synonyms.
- Groq LLM generation and Google Speech/gTTS voice features require an active internet connection.
- Local JSON storage is designed for demos and small-scale deployments rather than high-concurrency production traffic.

---

## 🚀 Future Enhancements

- Dense vector embeddings (FAISS / ChromaDB) for hybrid semantic + lexical retrieval.
- Database migration (PostgreSQL / Supabase) for scalable ticket and analytics storage.
- Local LLM support via Ollama for fully offline generative responses.
- Automated email/Discord webhook notifications when admins reply to a ticket.
- Multi-turn conversational memory and Hinglish query support.

---

## 👩‍💻 Developer

**Prerna Prashar**
- **Email:** prernaprashar7170@gmail.com
- **GitHub:** [Prerna-Prahsar](https://github.com/Prerna-Prahsar)
- **Degree:** B.Tech
- **Department:** Computer Science and Engineering (AIML)
- **Institution:** Haldia Institute of Technology
- **Academic Year:** 2025–2026

---

## 📄 License

Developed for educational, academic, and portfolio purposes.
