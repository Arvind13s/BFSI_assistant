from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

class RAGSystem:
    def __init__(self):
        self.embedding_func = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        self.vector_store = None

    def ingest_policy(self, filepath):
        try:
            with open(filepath, 'r') as f:
                text = f.read()
        except FileNotFoundError:
            return

        splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
        chunks = splitter.split_text(text)
        documents = [Document(page_content=chunk) for chunk in chunks]
        
        self.vector_store = Chroma.from_documents(
            documents, 
            self.embedding_func, 
            collection_name="policy_docs"
        )

    def retrieve(self, query, k=3):
        if not self.vector_store:
            return ""
        
        docs = self.vector_store.similarity_search(query, k=k)
        return "\n".join([doc.page_content for doc in docs])