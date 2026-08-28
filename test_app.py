import unittest
from app import sumar, multiplicar


class TestApp(unittest.TestCase):

    def test_sumar(self):
        self.assertEqual(sumar(2, 3), 5)

    def test_multiplicar(self):
        self.assertEqual(multiplicar(4, 5), 20)


if __name__ == "__main__":
    unittest.main()
