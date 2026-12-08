import unittest

def add(a, b):
    return a + b

class TestMath(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(9, 3), 5)


if __name__ == '__main__':
    unittest.main(98)
