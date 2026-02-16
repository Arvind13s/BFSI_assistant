#!/bin/bash
ollama serve &
sleep 5
ollama pull phi3
streamlit run gui_app.py --server.port=8501 --server.address=0.0.0.0