"""
Triangles Program
Author: Justin Baumann
Date: 10/02/2025
Course: SSW 567
HW 03C
I pledge my honor that I have abided by the Stevens Honor System
"""

import unittest


def classify_triangle(a: int, b: int, c: int) -> str:
    """
    Classify a triangle based on side lengths.

    Args:
        a (int): length of side a
        b (int): length of side b
        c (int): length of side c

    Returns:
        str: type of triangle ("Equilateral", "Isosceles", "Scalene",
             optionally with " Right"), or "Not a valid triangle"
    """
    # Check for validity
    if (a + b <= c or a + c <= b or b + c <= a):
        return "Not a valid triangle"

    # Base classification
    if a == b == c:
        triangle_type = "Equilateral"
    elif a == b or a == c or b == c:
        triangle_type = "Isosceles"
    else:
        triangle_type = "Scalene"

    # Check Pythagorean theorem for right triangle
    if (a**2 + b**2 == c**2 or
            a**2 + c**2 == b**2 or
            b**2 + c**2 == a**2):
        triangle_type += " Right"

    return triangle_type


class TestClassifyTriangle(unittest.TestCase):
    """Unit tests for classify_triangle."""

    def test_equilateral(self):
        """Tests classification of an equilateral triangle."""
        self.assertEqual(classify_triangle(5, 5, 5), "Equilateral")

    def test_isosceles(self):
        """Tests classification of an isosceles triangle."""
        self.assertEqual(classify_triangle(5, 5, 7), "Isosceles")

    def test_scalene(self):
        """Tests classification of a scalene triangle."""
        self.assertEqual(classify_triangle(4, 5, 6), "Scalene")

    def test_right_triangle(self):
        """Tests classification of a right triangle."""
        self.assertEqual(classify_triangle(3, 4, 5), "Scalene Right")

    def test_invalid(self):
        """Tests classification of an invalid triangle."""
        self.assertEqual(classify_triangle(1, 2, 3), "Not a valid triangle")


if __name__ == "__main__":
    unittest.main(verbosity=2)
