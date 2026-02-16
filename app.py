import sys
from langchain_ollama import OllamaLLM
from router import IntentRouter 
from rag_engine import RAGSystem 

MODEL_NAME = "phi3" 

class BFSI_Assistant:
    def __init__(self):
        try:
            self.llm = OllamaLLM(model=MODEL_NAME)
        except Exception as e:
            sys.exit(1)

        self.router = IntentRouter()
        self.router.ingest_data('alpaca_bfsi_data.json') 

        self.rag = RAGSystem()
        self.rag.ingest_policy('policy_docs.txt')

    def generate_response(self, user_query):
        cached_response = self.router.search(user_query, threshold=0.85)
        if cached_response:
            return cached_response

        context = self.rag.retrieve(user_query)
        
        if not context:
            return "I cannot answer that based on official policy."

        prompt = f"""[INST] 
You are a helpful banking assistant. Use the official policy Context below to answer the user.

CONTEXT:
{context}

USER QUESTION: 
{user_query}

INSTRUCTIONS:
1. Answer the question based strictly on the context.
2. If the user provides a loan amount, apply the interest rates from the context to their request.
3. Do not say I don't know just because the exact number isn't in the text; use the percentages provided.
4. Keep the response professional and direct.
5. Answer the question according to the currency and locale specified in the context (e.g., if the context is about Indian banking, use INR and Indian financial norms).
[/INST]"""
        
        response = self.llm.invoke(prompt)
        
        return response

if __name__ == "__main__":
    bot = BFSI_Assistant()
    print(bot.generate_response("What is the minimum salary for a personal loan?"))