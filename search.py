import sqlite3
import bow

def checklow(conn):
    conn.create_function(
        "CHECK_LOW", 1,
        str.lower
    )
def func_search(zapr, base_name):
    with sqlite3.connect(base_name) as conn:
        checklow(conn)
        res = {}
        for word in zapr:
            patt = f"%{word}%".lower()
            fa = conn.execute(
                '''
                SELECT * FROM messages
                WHERE CHECK_LOW(author) like ? or 
                CHECK_LOW(source) like ? or 
                CHECK_LOW(date) like ? or 
                CHECK_LOW(information) like ? 
                ''',
                (patt, patt, patt, patt)
            )
            res[word] = fa.fetchall()
    return res

def vectorize_search(zapros, base_name):
    with sqlite3.connect(base_name) as conn:
        fa = conn.execute('''SELECT * FROM messages''')
        res = fa.fetchall()

    #формируем documents
    documents = []
    for id in res:
        documents.append(id[4])
    #поиск используя векторы
    uniq_voc = bow.build_vocabulary(documents)
    query = bow.vectorize(zapros, uniq_voc)
    vectors = {}
    for id in range(len(documents)):
        vectors[id] = (documents[id], bow.vectorize(documents[id], uniq_voc))
    return(bow.rank_documents(query, vectors))
