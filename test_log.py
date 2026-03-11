import unittest
import math
from parameterized import parameterized
from app.main import Calculator
from app.error import InvalidInputException


class TestLog(unittest.TestCase):
    """Тесты для метода log класса Calculator"""

    def setUp(self):
        """Фикстура: создаём экземпляр калькулятора перед каждым тестом"""
        self.calc = Calculator()

    # 1. Тест на корректные значения (валидные входные данные)
    @parameterized.expand([
        ("positive_integers", 8, 2, 3.0),
        ("positive_floats", 27.0, 3.0, 3.0),
        ("fractional_base", 4, 0.5, -2.0),
        ("fractional_argument", 0.125, 2, -3.0),
        ("base_greater_than_1", 100, 10, 2.0),
    ])
    def test_log_valid(self, name, a, base, expected):
        """Проверка корректных значений"""
        actual = self.calc.log(a, base)
        self.assertAlmostEqual(actual, expected, places=10)

    # 2. Тест на неправильные типы данных (ожидаем TypeError)
    @parameterized.expand([
        ("string_a", "8", 2, TypeError),
        ("string_base", 8, "2", TypeError),
        ("none_a", None, 2, TypeError),
        ("none_base", 8, None, TypeError),
        ("list_a", [8], 2, TypeError),
        ("dict_base", 8, {}, TypeError),
    ])
    def test_log_invalid_types(self, name, a, base, expected_exception):
        """Проверка, что при нечисловых аргументах выбрасывается TypeError"""
        with self.assertRaises(expected_exception):
            self.calc.log(a, base)

    # 3. Тест на значения вне ОДЗ (ожидаем InvalidInputException)
    @parameterized.expand([
        ("a_negative", -1, 2, InvalidInputException),
        ("a_zero", 0, 2, InvalidInputException),
        ("a_one", 1, 2, InvalidInputException),
        ("base_negative", 2, -1, InvalidInputException),
        ("base_zero", 2, 0, InvalidInputException),
        ("a_negative_base_negative", -2, -2, InvalidInputException),
        ("a_zero_base_zero", 0, 0, InvalidInputException),
        ("a_one_base_one", 1, 1, InvalidInputException),
    ])
    def test_log_out_of_domain(self, name, a, base, expected_exception):
        """Проверка, что при значениях вне ОДЗ выбрасывается InvalidInputException"""
        with self.assertRaises(expected_exception):
            self.calc.log(a, base)


if __name__ == '__main__':
    unittest.main()