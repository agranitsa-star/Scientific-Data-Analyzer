import numpy as np


def test_basic_formula_calculation():
    """Тест вычисления простой формулы"""
    # Создаём тестовые данные
    columns_data = {
        'А': np.array([1.0, 2.0, 3.0]),
        'Б': np.array([4.0, 5.0, 6.0])
    }

    # Создаём безопасное окружение (как в основном коде)
    safe_dict = {}
    for name, data in columns_data.items():
        safe_dict[name] = data

    # Добавляем математические функции
    safe_dict.update({
        'sqrt': np.sqrt,
        'abs': np.abs,
        'exp': np.exp,
        'log': np.log,
        'sin': np.sin,
        'cos': np.cos,
        'pi': np.pi,
        'e': np.e,
    })

    # Тестируем простую формулу
    formula = "А * Б"
    result = eval(formula, {"__builtins__": {}}, safe_dict)

    expected = np.array([4.0, 10.0, 18.0])
    np.testing.assert_array_equal(result, expected)


def test_math_functions():
    """Тест математических функций"""
    columns_data = {'А': np.array([4.0, 9.0, 16.0])}

    safe_dict = {'А': columns_data['А']}
    safe_dict.update({'sqrt': np.sqrt, 'log': np.log})

    # Тест sqrt
    result_sqrt = eval("sqrt(А)", {"__builtins__": {}}, safe_dict)
    expected_sqrt = np.array([2.0, 3.0, 4.0])
    np.testing.assert_array_equal(result_sqrt, expected_sqrt)