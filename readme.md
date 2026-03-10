# 🏦 BFSI-Bank AI Assistant (Local LLM + RAG)

A high-reliability AI Banking Assistant designed to answer customer queries about loans, EMIs, and policies without "hallucinating" fake rates.

## 🚀 Features
* **Local LLM:** Uses **Microsoft Phi-3** (via Ollama) for privacy and offline capability.
* **RAG Engine:** Retrieves exact interest rates from a secure `policy_docs.txt` file.
* **Strict Guardrails:** Refuses to guess financial numbers; only quotes official data.
* **Dockerized:** Runs anywhere with a single command.

## 🛠️ Tech Stack
* **Backend:** Python 3.11, LangChain
* **AI Engine:** Ollama (Phi-3 Mini)
* **Vector DB:** ChromaDB
* **Frontend:** Streamlit

## 📦 How to Run (Docker)
1.  **Build the Image:**
    ```bash
    docker build -t bfsi-assistant .
    ```

2.  **Run the Container:**
    ```bash
    docker run -p 8501:8501 -v ollama_models:/root/.ollama bfsi-assistant
    ```

3.  **Open Browser:**
    Go to `http://localhost:8501`

## 🧪 Sample Queries
* "What is the interest rate for a Home Loan?"
* "I want a personal loan of 5 lakhs. What is the eligibility?"
* "What happens if I miss an EMI payment?"
