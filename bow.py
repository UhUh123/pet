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
    cos_sim = np.dot(vec_a, vec_b) / (np.linalg.norm(vec_a) + np.linalg.norm(vec_a))
    return cos_sim
