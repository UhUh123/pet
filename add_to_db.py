import json
import sqlite3

with open('messages.json', 'r', encoding='utf-8') as mess_base:
    loader = json.load(mess_base)

with sqlite3.connect('messages.sqlite') as conn:
    for message in loader:
        cur = conn.execute('''
            INSERT OR IGNORE INTO messages (author, source, date, information)
            VALUES(?, ?, ?, ?)
            ''', (message['author'], message['source'], message['date'], message['information'])
        )
    fa = conn.execute('''SELECT * FROM messages''')    
    row = fa.fetchall()
    for rows in row:
        print(rows)