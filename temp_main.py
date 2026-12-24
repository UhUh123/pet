import bow


documents = [
    "Экзамен по сетям",
    "Экзамен по алгоритмам",
    "Сети сети экзамен"
]
zapros = "экзамен по сетям"

uniq_voc = bow.build_vocabulary(documents)
query = bow.vectorize(zapros, uniq_voc)
vectors = {}
for text in documents:
    vectors[text] = bow.vectorize(text, uniq_voc)
print(bow.rank_documents(query, vectors))

    

