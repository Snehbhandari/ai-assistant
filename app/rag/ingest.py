import faiss
import pickle
import numpy as np
from app.llm import get_embedding

VECTOR_DB_PATH = "app/storage/vector.index"
DOCS_PATH = "data/company_docs.txt"

def ingest():
    with open(DOCS_PATH, "r") as f:
        docs = f.read().split("\n\n")

    embeddings = [get_embedding(doc) for doc in docs]

    dim = len(embeddings[0])
    index = faiss.IndexFlatL2(dim)
    index.add(np.array(embeddings).astype("float32"))

    with open(VECTOR_DB_PATH, "wb") as f:
        pickle.dump((index, docs), f)


    print("Documents ingested into vector DB.")

if __name__ == "__main__":
    ingest()

