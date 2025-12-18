# services/similarity.py


import numpy as np
from logger import log

#Calculate cosine similarity between two vectors
def cosine_similarity(vec1: list, vec2: list) -> float:    
    log("Calculating cosine similarity")

    v1 = np.array(vec1)
    v2 = np.array(vec2)

    similarity = np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))
    log(f"Cosine similarity score: {similarity}")

    return similarity