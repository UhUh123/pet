import unittest
import sqlite3
from search import checklow

class CalcTest(unittest.TestCase):
    def setUp(self):
        self.conn = sqlite3.connect(':memory:')

    def tearDown(self):
        self.conn.close()

    def testLowerCaseKirillic(self):
        checklow(self.conn)
        val = self.conn.execute("SELECT CHECK_LOW('ПрИвЕт')").fetchone()[0]
        self.assertEqual(val, 'привет')
        
if __name__ == '__main__':
    unittest.main()