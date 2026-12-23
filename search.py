import sqlite3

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