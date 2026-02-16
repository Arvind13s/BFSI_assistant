import json
import chromadb
from sentence_transformers import SentenceTransformer

class IntentRouter:
    def __init__(self):
        self.chroma_client = chromadb.Client()
        self.collection = self.chroma_client.get_or_create_collection(name="intent_cache")
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.data_store = {}

    def ingest_data(self, filepath):
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        for idx, item in enumerate(data):
            embedding = self.model.encode(item['input']).tolist()
            self.collection.add(
                embeddings=[embedding],
                documents=[item['input']],
                ids=[str(idx)]
            )
            self.data_store[str(idx)] = item['output']

    def search(self, query, threshold=0.85):
        query_embedding = self.model.encode(query).tolist()
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=1
        )
        
        if results['distances'][0] and results['distances'][0][0] < (1 - threshold):
            doc_id = results['ids'][0][0]
            return self.data_store.get(doc_id)
        
        return None