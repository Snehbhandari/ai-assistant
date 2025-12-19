# AI Lawn Service Assistant

A conversational AI agent designed for "Lawn Buddies" to automate customer support, sales inquiries, and scheduling. This project demonstrates a full-stack implementation of a context-aware AI system using Retrieval-Augmented Generation (RAG).

## Project Overview
This system serves as a 24/7 digital employee that can:
- **Answer Customer Questions**: Instantly retrieves policy and service info.
- **Provide Quotes**: Calculates pricing based on service tiers.
- **Capture Leads**: Logs every interaction into a CRM system.

## 🏗 Architecture & Design Decisions

### 1. Retrieval-Augmented Generation (RAG) vs. Fine-tuning
**Decision**: I chose **RAG** over fine-tuning a model.
- **Reasoning**: Lawn care pricing and policies change frequently. RAG allows the system to update the `company_docs.txt` file and re-ingest data immediately without expensive model retraining. It ensures the AI always has the latest facts.

### 2. Backend: FastAPI
**Decision**: Built with **FastAPI**.
- **Reasoning**: FastAPI provides high performance (asynchronous) and automatic documentation (Swagger UI). It is lightweight and perfect for serving both the RAG API and the static frontend files.

### 3. Vector Database: FAISS (Local)
**Decision**: Used **FAISS (Facebook AI Similarity Search)** for local vector storage.
- **Reasoning**: For a demo/on-premise deployment, FAISS is extremely fast and doesn't require an external cloud database service. It keeps the architecture self-contained and easy to deploy.

### 4. CRM Integration: Local JSON/SQLite
**Decision**: Implemented a lightweight **File-based CRM**.
- **Reasoning**: To demonstrate the "Loop Closure" (AI -> Data -> Business Value), I implemented a local logging system. This simulates pushing data to a real CRM (like Salesforce or HubSpot) without needing complex API keys for this demo.

### 5. Frontend: Vanilla JS + CSS
**Decision**: Built with **Standard Web Technologies** (No Framework).
- **Reasoning**: Keeps the build process simple (no `npm build` steps required for the UI) and demonstrates strong fundamentals in DOM manipulation and CSS styling. The UI is designed to be "Drop-in Ready" for any existing website.

### 6. Service Layer Architecture
**Decision**: Separated business logic into `app/services/`.
- **Reasoning**: To ensure scalable and maintainable code, I decoupled the API routes (`main.py`) from the core logic (`ChatService`). This makes testing easier and allows for cleaner integration of future features like Pricing or Scheduling engines.

## 🛠 Tech Stack

- **Language**: Python 3.9+
- **API Framework**: FastAPI
- **LLM**: Google Gemini 1.5 Flash (via `google-generativeai`)
- **Embedding**: Gemini Embedding Model
- **Vector Store**: FAISS
- **Frontend**: HTML5, CSS3, Vanilla JavaScript

## 🚀 Setup & Usage

### 1. Prerequisites
- Python 3.x installed.
- A valid Google Gemini API Key in `.env`.

### 2. Installation
```bash
pip install -r requirements.txt
```

### 3. Ingest Knowledge Base
Process the company documents into the vector database:
```bash
python3 -m app.rag.ingest
```

### 4. Run the Application
```bash
uvicorn app.main:app --reload
```
Visit **http://127.0.0.1:8000/static/index.html** to interact with the assistant.

## File Structure
- `app/`: Application source code.
    - `main.py`: API entry point.
    - `models/`: Pydantic data schemas (`schemas.py`).
    - `services/`: Business logic (`chat_service.py`, `guardrails.py`, `pricing.py`).
    - `rag/`: Logic for document ingestion and retrieval.
    - `crm.py`: Interaction logger.
- `data/`: Knowledge base text files.
- `static/`: Frontend assets.
