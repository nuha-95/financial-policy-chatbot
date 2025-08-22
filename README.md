# Finance Policy Chatbot

A simple AI-powered chatbot that answers questions about the provided financial policy PDF using semantic search and conversation memory.

## Features
- Parses the financial policy PDF and splits into chunks.
- Embeds chunks with `sentence-transformers`.
- Stores and retrieves using **ChromaDB**.
- Chat UI with **Streamlit**.
- Lightweight conversation memory.

## Setup
```bash
git clone https://github.com/nuha-95/financial-policy-chatbot.git
cd finance-policy-chatbot
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```
## Run Project
1. Put your policy document in `data/` (e.g. `data/For Task - Policy file.pdf`)
2. Run the ingestion step:
```bash
python ingest.py
```
3. Start the chatbot:
```bash
streamlit run app.py
```
