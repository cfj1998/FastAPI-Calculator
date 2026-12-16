import math
import sys
import os
import fastapi

import unittest
import main

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), ".")))

class TestBasicOperations(unittest.TestCase):
    def test_addition(self):
        result = main.addition(5, 3)
        self.assertEqual(result, 8)

    def test_subtraction(self):
        result = main.subtraction(8, 4)
        self.assertEqual(result, 4)

    def test_multiplication(self):
        result = main.multiplication(8, 7)
        self.assertEqual(result, 56)

    def test_divide(self):
        result = main.division(30, 15)
        self.assertEqual(result, 2)
        with self.assertRaises(fastapi.HTTPException):
            main.division(30, 0)

    def test_sqrt(self):
        result = main.sqrt(2)
        self.assertEqual(result, math.sqrt(2))
        with self.assertRaises(fastapi.HTTPException):
            main.sqrt(-5)

    def test_power(self):
        result = main.power(3, 2)
        self.assertEqual(result, 8)

    def test_is_prime(self):
        self.assertTrue(main.is_prime(2))
        self.assertFalse(main.is_prime(1))
        self.assertFalse(main.is_prime(9))

    def test_factorial(self):
        result = main.factorial(5)
        self.assertEqual(result, 120)

if __name__ == "__main__":
    unittest.main()

