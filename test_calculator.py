import unittest
from main import calculate

class CalculatorTests(unittest.TestCase):
    def test_pass(self): self.assertEqual(calculate([80,90,70,85,75]), (400,80,'A','Pass'))
    def test_fail(self): self.assertEqual(calculate([39,100,100,100,100])[2:], ('F','Fail'))
    def test_boundary(self): self.assertEqual(calculate([40]*5), (200,40,'D','Pass'))
    def test_invalid(self):
        with self.assertRaises(ValueError): calculate([101]*5)
    def test_count(self):
        with self.assertRaises(ValueError): calculate([50])

if __name__ == '__main__': unittest.main()
