
import os
import faiss
import pickle
from sentence_transformers import SentenceTransformer
from agent.logger import Logger


class Retriever:
    def __init__(self, docs_dir, index_path='data/faiss.index', model_name='all-MiniLM-L6-v2', logger=None):
        self.docs_dir = docs_dir
        self.index_path = index_path
        self.model = SentenceTransformer(model_name)
        self.logger = logger or Logger("Retriever")
        self.texts, self.embeddings = self._load_docs()
        self.index = self._build_or_load_index()

    def _load_docs(self):
        texts = []
        for root, _, files in os.walk(self.docs_dir):
            for fname in files:
                if fname.endswith('.md') or fname.endswith('.txt'):
                    file_path = os.path.join(root, fname)
                    with open(file_path, encoding='utf-8') as f:
                        texts.append(f.read())
                        self.logger.info(f"Loaded document: {file_path}")
        if not texts:
            self.logger.error(f"No documents found in {self.docs_dir}.")
        embeddings = self.model.encode(texts) if texts else []
        return texts, embeddings

    def _build_or_load_index(self):
        if os.path.exists(self.index_path):
            self.logger.info(f"Loading FAISS index from {self.index_path}")
            with open(self.index_path, 'rb') as f:
                return pickle.load(f)
        if self.embeddings is None or len(self.embeddings) == 0 or (hasattr(self.embeddings, 'size') and self.embeddings.size == 0):
            self.logger.error("No embeddings to build index.")
            raise ValueError("No embeddings to build index.")
        index = faiss.IndexFlatL2(self.embeddings.shape[1])
        index.add(self.embeddings)
        with open(self.index_path, 'wb') as f:
            pickle.dump(index, f)
        self.logger.info(
            f"Built new FAISS index and saved to {self.index_path}")
        return index

    def search(self, query, top_k=3):
        self.logger.info(f"Searching for: {query}")
        q_emb = self.model.encode([query])
        D, I = self.index.search(q_emb, top_k)
        results = [self.texts[i] for i in I[0]]
        self.logger.info(f"Top {top_k} results returned.")
        return results
