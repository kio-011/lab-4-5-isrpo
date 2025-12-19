import unittest
import math
import circle
import triangle
import rectangle
import square


class CircleTestCase(unittest.TestCase):
    def test_area_positive_radius(self):
        """Тест площади окружности с положительным радиусом"""
        res = circle.area(5)
        self.assertAlmostEqual(res, math.pi * 25, places=5)
    
    def test_perimeter_positive_radius(self):
        """Тест периметра окружности с положительным радиусом"""
        res = circle.perimeter(3)
        self.assertAlmostEqual(res, 2 * math.pi * 3, places=5)


class TriangleTestCase(unittest.TestCase):
    def test_area_right_triangle(self):
        """Тест площади прямоугольного треугольника 3-4-5"""
        res = triangle.area(3, 4, 5)
        self.assertAlmostEqual(res, 6.0, places=5)
    
    def test_perimeter_equilateral(self):
        """Тест периметра равностороннего треугольника"""
        res = triangle.perimeter(5, 5, 5)
        self.assertEqual(res, 15)


class RectangleTestCase(unittest.TestCase):
    def test_area_standard(self):
        """Тест площади прямоугольника со стандартными размерами"""
        res = rectangle.area(5, 10)
        self.assertEqual(res, 50)
    
    def test_perimeter_standard(self):
        """Тест периметра прямоугольника со стандартными размерами"""
        res = rectangle.perimeter(3, 7)
        self.assertEqual(res, 20)


class SquareTestCase(unittest.TestCase):
    def test_area_positive_side(self):
        """Тест площади квадрата с положительной стороной"""
        res = square.area(4)
        self.assertEqual(res, 16)
    
    def test_perimeter_positive_side(self):
        """Тест периметра квадрата с положительной стороной"""
        res = square.perimeter(5)
        self.assertEqual(res, 20)


