import bow


documents = [
    "Экзамен по сетям",
    "Экзамен по алгоритмам",
    "Сети сети экзамен"
]

uniq_voc = bow.build_vocabulary(documents)
vectors = []
for text in documents:
    vectors.append(bow.vectorize(text, uniq_voc))

for i in range(len(vectors) - 1):
    sim = bow.cosine_similarity(vectors[i], vectors[i+1])
    print(vectors[i], vectors[i+1], sim)



