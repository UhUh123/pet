import unittest
import sqlite3
import os
import tempfile
from contextlib import closing
from search import checklow, func_search

class CheckLowerCase(unittest.TestCase):
    def setUp(self):
        self.conn = sqlite3.connect(':memory:')

    def tearDown(self):
        self.conn.close()

    def test_Lower_Case_Kirillic(self):
        checklow(self.conn)
        val = self.conn.execute("SELECT CHECK_LOW('ПрИвЕт')").fetchone()[0]
        self.assertEqual(val, 'привет')


class CheckSearchFunc(unittest.TestCase):
    def setUp(self):
        dr, self.db_path = tempfile.mkstemp(suffix='.sqlite')
        os.close(dr)

        with closing(sqlite3.connect(self.db_path)) as conn:
            with conn:
                conn.execute('''
                    CREATE TABLE messages
                    (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                    author TEXT NOT NULL, 
                    source TEXT NOT NULL, 
                    date TEXT NOT NULL, 
                    information TEXT NOT NULL)
                    ''')
                self.rows = [
                        (1, 'Петя', 'telegram', '2024-01-15', 'День добрый'),
                        (2, 'Староста', 'ВК', '2024-02-20', 'Вечер в хату'),
                        (3, 'петя', 'email', '2024-03-10', 'Скоро экз'),
                        (4, 'Игорь Петрович', 'Почта', '2024-04-05', 'что-то там, где-то тут'),]
                conn.executemany('INSERT INTO messages VALUES (?, ?, ?, ?, ?)', self.rows)

    def tearDown(self):
        os.unlink(self.db_path)


    def test_search_found(self):
        res = func_search({'Петя'}, self.db_path)
        expected = {(1, 'Петя', 'telegram', '2024-01-15', 'День добрый'), (3, 'петя', 'email', '2024-03-10', 'Скоро экз')}
        self.assertCountEqual(res['Петя'], expected)
        self.assertEqual(len(res['Петя']), 2)

    def test_search_not_found(self):
        res = func_search({'wow'}, self.db_path)
        self.assertIn('wow', res)
        self.assertEqual(res['wow'], [])

    def test_case_insensitive_search(self):
        expected = {(1, 'Петя', 'telegram', '2024-01-15', 'День добрый'), (3, 'петя', 'email', '2024-03-10', 'Скоро экз')}
        for word in ('Петя', 'петя', 'ПЕТЯ', 'ПеТя'):
            with self.subTest(word=word):
                rows = func_search({word}, self.db_path)[word]
                self.assertCountEqual(expected, rows)

if __name__ == '__main__':
    unittest.main()