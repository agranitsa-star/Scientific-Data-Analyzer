import os
import tempfile
import numpy as np
from main import load_columns_dynamically


def test_load_simple_data():
    """Тест загрузки простых данных"""
    # Создаём временный файл с данными
    test_data = """col1 col2
                    1.0 2.0
                    3.0 4.0
                    5.0 6.0"""

    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        f.write(test_data)
        temp_filename = f.name

    try:
        # Загружаем данные
        result = load_columns_dynamically(temp_filename)

        # Проверяем результаты
        assert 'А' in result, "Должна быть колонка 'А'"
        assert 'Б' in result, "Должна быть колонка 'Б'"
        assert len(result['А']) == 3, "Должно быть 3 строки"
        assert result['А'][0] == 1.0, "Первое значение должно быть 1.0"
        assert result['Б'][1] == 4.0, "Второе значение Б должно быть 4.0"

    finally:
        # Удаляем временный файл
        os.unlink(temp_filename)


def test_load_with_nan():
    """Тест загрузки данных с некорректными значениями"""
    test_data = """x y
                    1.0 inf
                    2.0 NaN
                    3.0 -"""

    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        f.write(test_data)
        temp_filename = f.name

    try:
        result = load_columns_dynamically(temp_filename)

        # Проверяем, что данные загружены
        assert 'А' in result
        assert 'Б' in result
        assert len(result['А']) == 3

        # Проверяем, что некорректные значения стали NaN
        assert np.isnan(result['Б'][1]), "NaN должен остаться NaN"
        assert np.isnan(result['Б'][2]), "'-' должен стать NaN"

    finally:
        os.unlink(temp_filename)