FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y curl build-essential zstd \
    && rm -rf /var/lib/apt/lists/*


COPY requirements.txt .

RUN pip install --no-cache-dir torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

RUN pip install --no-cache-dir -r requirements.txt

RUN curl -fsSL https://ollama.com/install.sh | sh

COPY app.py .
COPY gui_app.py .
COPY router.py .
COPY rag_engine.py .
COPY alpaca_bfsi_data.json .
COPY policy_docs.txt .
COPY start.sh .


RUN chmod +x start.sh
EXPOSE 8501
CMD ["./start.sh"]