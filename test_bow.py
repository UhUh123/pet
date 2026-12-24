import unittest
from bow import tokenize, build_vocabulary, vectorize, cosine_similarity

class TestTokenz(unittest.TestCase):
    def test_tokenize(self):
        self.assertCountEqual(tokenize("Экзамен по сетям! Сетям 123"), ['экзамен', 'по', 'сетям', 'сетям', '123'])
        self.assertCountEqual(tokenize(""), [])

class TestVocabulary(unittest.TestCase):
    def test_vocabul(self):
        self.assertCountEqual(build_vocabulary(['экзамен по', 'сетям', 'сетям 123']), ['123', 'по', 'сетям', 'экзамен'])

class TestVectorize(unittest.TestCase):
    def setUp(self):
        
        self.documents = [
            "Экзамен по сетям",
            "Экзамен по алгоритмам",
            "Сети сети экзамен"]
        
    def test_vectorize(self):
        uniq_voc = build_vocabulary(self.documents)
        cases = [
            ("Экзамен по сетям",       [0, 1, 0, 1, 1]),
            ("Экзамен по алгоритмам",  [1, 1, 0, 0, 1]),
            ("Сети сети экзамен",      [0, 0, 2, 0, 1]),
        ]
        for test, expec in cases:
            vec = vectorize(test, uniq_voc)
            self.assertEqual(vec, expec)

class TestCosineSimilarity(unittest.TestCase):
    def testCosine(self):
        a = [1, 1, 0, 0, 1]
        b = [0, 1, 0, 1, 1]
        self.assertEqual(cosine_similarity(a, b), 0.6666666666666667)