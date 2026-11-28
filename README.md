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

         ## 👩‍💻 Developer

**Prerna Prashar**
- **Email:** prernaprashar7170@gmail.com
- **GitHub:** [Prerna-Prahsar](https://github.com/Prerna-Prahsar)
- **Degree:** B.Tech
- **Department:** Computer Science and Engineering (AIML)
- **Institution:** Haldia Institute of Technology
- **Academic Year:** 2025–2026