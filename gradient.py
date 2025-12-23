import numpy as np
import matplotlib.pyplot as plt
import math

# Класс для функции и ее производной

class MathFunction:
    """
    Класс для работы с математической функцией y(x) = x^3 * e^(ln(x)*ln(x)
    """

    def __init__(self):
        #Инициализация функции
        self.name = "y(x) = x^3 * e^(ln^2(x))"
        print(f"Создана функция: {self.name}")

    def value(self, x):

        # Вычисляем значение функции: y(x) = x^3 * e^(ln^2(x))
        ln_x = math.log(x)
        exp_part = math.exp(ln_x * ln_x)  # e^(ln^2(x))
        result = (x*x*x) * exp_part

        return result

    def derivative(self, x):
        """
        Вычисляет значение производной в точке x

        """

        # Формула производной: y' = x^2 * e^(ln^2(x)) * (3 + 2*ln(x))
        ln_x = math.log(x)
        exp_part = math.exp(ln_x ** 2)  # e^(ln^2(x))

        # Вычисляем производную
        result = (x ** 2) * exp_part * (3 + 2 * ln_x)

        return result

    def print_derivative_formula(self):
        """Выводит формулу производной"""
        print("Исходная функция: y(x) = x^3 * e^(ln^2(x))")
        print("\nПроизводная функции:")
        print("dy/dx = x^2 * e^(ln^2(x)) * (3 + 2*ln(x))")
        print("\nВ LaTeX:")
        print(r"$\frac{dy}{dx} = x^2 e^{\ln^2 x} \cdot (3 + 2\ln x)$")



# Класс для градиентного спуска

class GradientDesc:
    """
    Класс для поиска минимума функции методом градиентного спуска
    """

    def __init__(self, math_function, learning_rate=0.01):
        """
        Инициализация градиентного спуска

        Аргументы:
        math_function -- объект класса MathFunction
        learning_rate -- скорость обучения (по умолчанию 0.01)
        """
        self.function = math_function
        self.learning_rate = learning_rate
        self.points_history = []  # история точек
        self.values_history = []  # история значений функции

        print(f"\nСоздан объект GradientDescent")
        print(f"Скорость обучения: {learning_rate}")

    def find_minimum(self, x_start, max_steps=100, threshold=1e-6):
        """
        Ищет минимум функции методом градиентного спуска

        Аргументы:
        x_start -- начальная точка
        max_steps -- максимальное число шагов
        threshold -- порог остановки

        Возвращает:
        history -- список всех точек, полученных на каждом шаге
        """
        # Начинаем с начальной точки
        current_x = x_start

        # Очищаем историю
        self.points_history = [current_x]
        self.values_history = [self.function.value(current_x)]

        print(f"Начальная точка: x0 = {x_start}")
        print(f"Максимальное число шагов: {max_steps}")
        print(f"Порог остановки: {threshold}")
        print("-" * 40)

        # Градиентный спуск
        for step in range(max_steps):
            # Вычисляем градиент (производную) в текущей точке
            gradient = self.function.derivative(current_x)

            if gradient is None:
                print(f"Ошибка: градиент не определен в точке {current_x}")
                break

            # Запоминаем старую точку
            old_x = current_x

            # Обновляем точку: идем против градиента (в сторону минимума)
            current_x = current_x - self.learning_rate * gradient

            # Сохраняем историю
            self.points_history.append(current_x)
            self.values_history.append(self.function.value(current_x))

            # Проверяем условие остановки
            change = abs(current_x - old_x)
            if change < threshold:
                print(f"\nДостигнут порог остановки на шаге {step + 1}")
                print(f"Изменение x: {change:.8f} < {threshold}")
                break

            # Выводим информацию о шаге
            if step < 3 or (step + 1) % 10 == 0:
                print(f"Шаг {step + 1:3d}: x = {current_x:.6f}, градиент = {gradient:.6f}, изменение = {change:.6f}")

        print(f"\nГрадиентный спуск завершен за {len(self.points_history) - 1} шагов")
        print(f"Финальная точка: x = {current_x:.6f}")
        print(f"Значение функции: y = {self.function.value(current_x):.6f}")

        return self.points_history

    def get_history(self):
        """Возвращает историю точек и значений функции"""
        return self.points_history, self.values_history

#Класс для визуализации

class FunctionPlotter:
    """
    Класс для построения графиков функции и процесса градиентного спуска
    """

    def __init__(self, math_function):
        """
        Инициализация построителя графиков

        Аргументы:
        math_function -- объект класса MathFunction
        """
        self.function = math_function
        print(f"\nСоздан объект FunctionPlotter для функции {math_function.name}")

    def find_real_minimum(self, x_start=0.05, x_end=5):
        """
        Ищет реальный минимум функции численными методами

        Аргументы:
        x_start -- начало интервала поиска
        x_end -- конец интервала поиска

        Возвращает:
        x_min -- точка минимума
        y_min -- значение минимума
        """

        # Создаем много точек на интервале
        x_values = np.linspace(x_start, x_end, 1000)
        y_values = []

        for x in x_values:
            y = self.function.value(x)
            if y is not None:
                y_values.append(y)
            else:
                y_values.append(np.nan)

        # Находим минимум
        y_values_array = np.array(y_values)
        min_index = np.nanargmin(y_values_array)
        x_min = x_values[min_index]
        y_min = y_values[min_index]

        print(f"Реальный минимум найден в точке x = {x_min:.6f}")
        print(f"Значение минимума: y = {y_min:.6f}")

        return x_min, y_min, x_values, y_values

    def plot_function_and_gradient_descent(self, grad_desc, x_start=0.1, x_end=1):
        """
        Строит график функции и точек градиентного спуска

        Аргументы:
        gradient_descent -- объект класса GradientDescent
        x_start -- начало интервала для графика
        x_end -- конец интервала для графика
        """

        # Находим реальный минимум
        x_min_real, y_min_real, x_vals, y_vals = self.find_real_minimum(x_start, x_end)

        # Получаем историю градиентного спуска
        points_history, values_history = grad_desc.get_history()

        # Создаем график
        plt.figure(figsize=(12, 8))

        # 1. График функции
        plt.subplot(2, 2, 1)
        plt.plot(x_vals, y_vals, 'b-', linewidth=2, label='y(x) = x³·e^(ln²x)')
        plt.axhline(y=0, color='k', linestyle=':', alpha=0.3)
        plt.axvline(x=0, color='k', linestyle=':', alpha=0.3)
        plt.xlabel('x')
        plt.ylabel('y(x)')
        plt.title('График функции')
        plt.grid(True, alpha=0.3)
        plt.legend()

        # 2. Точки градиентного спуска на графике функции
        plt.subplot(2, 2, 2)
        plt.plot(x_vals, y_vals, 'b-', linewidth=1, alpha=0.7, label='Функция')

        # Рисуем точки градиентного спуска
        points = np.array(points_history)
        values = np.array(values_history)
        plt.scatter(points, values, c='red', s=50, alpha=0.7, label='Точки ГС')

        # Соединяем точки линиями
        for i in range(len(points) - 1):
            plt.plot([points[i], points[i + 1]], [values[i], values[i + 1]],
                     'r--', alpha=0.5, linewidth=0.8)

        # Реальный минимум
        plt.scatter([x_min_real], [y_min_real], c='green', s=200,
                    marker='*', label='Реальный минимум', zorder=5)

        plt.xlabel('x')
        plt.ylabel('y(x)')
        plt.title('Градиентный спуск на графике функции')
        plt.grid(True, alpha=0.3)
        plt.legend()

        # 3. История значений x во время градиентного спуска
        plt.subplot(2, 2, 3)
        steps = range(len(points_history))
        plt.plot(steps, points_history, 'go-', linewidth=2, markersize=5)
        plt.axhline(y=x_min_real, color='r', linestyle='--',
                    label=f'Реальный минимум: x={x_min_real:.4f}')
        plt.xlabel('Шаг градиентного спуска')
        plt.ylabel('x')
        plt.title('Изменение x во время градиентного спуска')
        plt.grid(True, alpha=0.3)
        plt.legend()

        # 4. История значений функции во время градиентного спуска
        plt.subplot(2, 2, 4)
        plt.plot(steps, values_history, 'mo-', linewidth=2, markersize=5)
        plt.axhline(y=y_min_real, color='r', linestyle='--',
                    label=f'Минимум: y={y_min_real:.4f}')
        plt.xlabel('Шаг градиентного спуска')
        plt.ylabel('y(x)')
        plt.title('Изменение y(x) во время градиентного спуска')
        plt.grid(True, alpha=0.3)
        plt.legend()

        plt.tight_layout()
        plt.show()

        # Выводим дополнительную информацию
        print(f"\nРезультаты градиентного спуска:")
        print(f"Начальная точка: {points_history[0]:.4f}")
        print(f"Финальная точка: {points_history[-1]:.4f}")
        print(f"Количество шагов: {len(points_history) - 1}")
        print(f"\nСравнение с реальным минимумом:")
        print(f"Реальный минимум: x = {x_min_real:.6f}, y = {y_min_real:.6f}")
        print(f"Найденный минимум: x = {points_history[-1]:.6f}, y = {values_history[-1]:.6f}")
        print(f"Разница: Δx = {abs(points_history[-1] - x_min_real):.6f}")

        return x_min_real, y_min_real

def main():
    """Основная функция программы"""

    # 1. Создаем объект функции
    my_function = MathFunction()

    # 2. Выводим формулу производной
    my_function.print_derivative_formula()

    # 3. Проверяем функцию dy(x0) - часть 2 задания

    test_points = [0.5, 1, 1.5, 2]
    for x0 in test_points:
        derivative_value = my_function.derivative(x0)
        if derivative_value is not None:
            print(f"dy({x0}) = {derivative_value:.6f}")

    # 4. Создаем объект градиентного спуска
    gd = GradientDesc(my_function, learning_rate=0.02)

    # 5. Ищем минимум (начинаем )
    history = gd.find_minimum(x_start=0.05, max_steps=70, threshold=1e-8)

    # 6. Создаем объект для визуализации и строим графики
    plotter = FunctionPlotter(my_function)
    real_min_x, real_min_y = plotter.plot_function_and_gradient_descent(gd, x_start=0.05, x_end=1)

if __name__ == "__main__":
    main()