"""
Тесты для проверки логики вычислений функции y(x) = x^3 * e^(ln^2(x))
и ее производной, а также работы градиентного спуска.
"""

import unittest
import math
import numpy as np

# Импортируем наши классы
from math_function_code import MathFunction, GradientDescent, FunctionPlotter


class TestMathFunction(unittest.TestCase):
    """Тесты для класса MathFunction"""

    def setUp(self):
        """Создаем объект функции перед каждым тестом"""
        self.func = MathFunction()

    def test_function_value_positive_x(self):
        print("\nТест 1: Проверка значений функции")

        # Тестовые данные: (x, ожидаемое_y)
        # Проверяем нескольких точек
        test_cases = [
            (1, 1),  # y(1) = 1^3 * e^(ln^2(1)) = 1 * e^0 = 1
            (math.e, math.e ** 4),  # y(e) = e^3 * e^(ln^2(e)) = e^3 * e^1 = e^4
            (0.5, 0.5 ** 3 * math.exp(math.log(0.5) ** 2)),  # По формуле
        ]

        for x, expected in test_cases:
            with self.subTest(x=x):
                result = self.func.value(x)
                self.assertAlmostEqual(result, expected, places=10,
                                       msg=f"Ошибка при x={x}: получено {result}, ожидалось {expected}")
                print(f"  ✓ y({x}) = {result:.6f}")

    def test_function_value_negative_x(self):
        print("\nТест 2: Проверка обработки отрицательных x")
        result = self.func.value(-1)
        self.assertIsNone(result, "Функция должна возвращать None для x <= 0")
        print("  Обработка отрицательных x работает корректно")

    def test_derivative_formula(self):
        print("\nТест 4: Проверка формулы производной")

        # Проверяем производную численно используя определение производной
        x = 2.0
        h = 1e-7  # Очень маленькое приращение

        # Численная производная: f'(x) ≈ (f(x+h) - f(x)) / h
        f_x = self.func.value(x)
        f_x_plus_h = self.func.value(x + h)
        numerical_derivative = (f_x_plus_h - f_x) / h

        # Аналитическая производная из нашей функции
        analytical_derivative = self.func.derivative(x)

        # Сравниваем
        difference = abs(numerical_derivative - analytical_derivative)
        self.assertLess(difference, 1e-5,
                        f"Разница между численной и аналитической производной слишком велика: {difference}")

        print(f"  Формула производной верна (разница: {difference:.2e})")
        print(f"    Численная: {numerical_derivative:.6f}")
        print(f"    Аналитическая: {analytical_derivative:.6f}")

    def test_derivative_special_points(self):
        print("\nТест 5: Проверка производной в специальных точках")

        # В точке x = 1: dy/dx = 1^2 * e^(ln^2(1)) * (3 + 2*ln(1)) = 1 * 1 * (3 + 0) = 3
        derivative_at_1 = self.func.derivative(1)
        self.assertAlmostEqual(derivative_at_1, 3, places=10,
                               msg=f"Производная в x=1 должна быть 3, получено {derivative_at_1}")
        print(f"  ✓ dy/dx(1) = {derivative_at_1:.6f} (ожидалось 3)")

        # В точке x = e: dy/dx = e^2 * e^(ln^2(e)) * (3 + 2*ln(e)) = e^2 * e^1 * (3 + 2) = 5e^3
        derivative_at_e = self.func.derivative(math.e)
        expected = 5 * math.e ** 3
        self.assertAlmostEqual(derivative_at_e, expected, places=10,
                               msg=f"Производная в x=e должна быть {expected}, получено {derivative_at_e}")
        print(f"  ✓ dy/dx(e) = {derivative_at_e:.6f} (ожидалось {expected:.6f})")

    def test_derivative_negative_x(self):
        print("\nТест 6: Проверка производной для отрицательных x")
        result = self.func.derivative(-1)
        self.assertIsNone(result, "Производная должна возвращать None для x <= 0")
        print("  Производная корректно обрабатывает отрицательные x")

class TestIntegration(unittest.TestCase):
    """Интеграционные тесты"""

    def test_full_pipeline(self):
        print("\nТест 7: Полный пайплайн программы")

        # 1. Создаем функцию
        func = MathFunction()

        # 2. Проверяем вычисление в точке
        value = func.value(2)
        self.assertIsNotNone(value, "Функция должна возвращать значение для x=2")

        # 3. Проверяем производную
        derivative = func.derivative(2)
        self.assertIsNotNone(derivative, "Производная должна вычисляться для x=2")

        # 4. Запускаем градиентный спуск
        gd = GradientDescent(func, learning_rate=0.02)
        history = gd.find_minimum(x_start=3.0, max_steps=20, threshold=1e-6)

        # 5. Ищем реальный минимум
        plotter = FunctionPlotter(func)
        x_min_real, y_min_real, _, _ = plotter.find_real_minimum(0.1, 3)

        # 6. Проверяем, что градиентный спуск привел к минимуму
        x_final = history[-1]
        difference = abs(x_final - x_min_real)

        print(f"  ✓ Функция вычисляется корректно: y(2) = {value:.6f}")
        print(f"  ✓ Производная вычисляется: dy/dx(2) = {derivative:.6f}")
        print(f"  ✓ Градиентный спуск выполнен: {len(history) - 1} шагов")
        print(f"  ✓ Реальный минимум: x={x_min_real:.6f}")
        print(f"  ✓ Градиентный спуск привел к: x={x_final:.6f}")
        print(f"  ✓ Разница: {difference:.6f}")

        self.assertLess(difference, 0.1,
                        f"Градиентный спуск должен сходиться к минимуму, разница: {difference}")


# Дополнительные вспомогательные функции для тестирования
def run_all_tests():

    # Создаем test suite
    suite = unittest.TestSuite()

    # Добавляем тесты
    suite.addTest(unittest.makeSuite(TestMathFunction))
    suite.addTest(unittest.makeSuite(TestIntegration))

    # Запускаем тесты с подробным выводом
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Выводим итоговую статистику
    print("\n" + "=" * 70)
    print("ИТОГИ ТЕСТИРОВАНИЯ")
    print("=" * 70)
    print(f"Всего тестов: {result.testsRun}")
    print(f"Пройдено: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Провалено: {len(result.failures)}")
    print(f"Ошибок: {len(result.errors)}")

    if result.failures:
        print("\nПроваленные тесты:")
        for test, traceback in result.failures:
            print(f"   {test}")

    if result.errors:
        print("\nТесты с ошибками:")
        for test, traceback in result.errors:
            print(f"    {test}")

    return result


if __name__ == "__main__":
    # Запускаем все тесты
    result = run_all_tests()

    # Возвращаем код выхода (0 - успех, 1 - есть ошибки)
    exit_code = 0 if result.wasSuccessful() else 1
    exit(exit_code)