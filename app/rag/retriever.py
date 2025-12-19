import pickle
import numpy as np
from app.llm import get_embedding

VECTOR_DB_PATH = "app/storage/vector.index"

def retrieve(query: str, k: int = 3):
    with open(VECTOR_DB_PATH, "rb") as f:
        index, docs = pickle.load(f)

    query_embedding = np.array([get_embedding(query)]).astype("float32")
    _, indices = index.search(query_embedding, k)

    return [docs[i] for i in indices[0]]

