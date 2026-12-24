import re
import numpy as np

def tokenize(text):
    return re.findall(r'\w+' ,text.lower())


def build_vocabulary(documents):
    voc = []
    for text in documents:
        voc.extend(tokenize(text)) 
    return sorted(set(voc))


def vectorize(text, uniq_vocabulary):
    text = tokenize(text)
    vec = []
    for word in uniq_vocabulary:    
        vec.append(text.count(word))
    return vec

def cosine_similarity(a, b):
    vec_a = np.array(a)
    vec_b = np.array(b)
    norm_a = np.linalg.norm(vec_a)
    norm_b = np.linalg.norm(vec_b)
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return float(np.dot(vec_a, vec_b) / (norm_a * norm_b))

def rank_documents(query, vectors):
    rank = []
    for key, val in vectors.items():
        if cosine_similarity(val[1], query) != 0.0:
            rank.append((val[0], round(cosine_similarity(val[1], query), 4)))
    return sorted(rank, key=lambda x: x[1], reverse=True)
