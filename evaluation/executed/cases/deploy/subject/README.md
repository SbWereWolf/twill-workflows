# CLI-калькулятор: строки и числа

Версия текущего выпуска выводится командой `python calc.py --version`. Стандартная библиотека Python; внешние пакеты не нужны. Проверено на Python 3.13.5 в POSIX-среде.

```sh
python calc.py concat 2 3     # 23: существующее строковое действие
python calc.py add 2 3        # 5: новое арифметическое действие
python calc.py add 0.1 0.2    # 0.3, без округления через float
python calc.py sub 7 2        # 5: первое число минус второе
python calc.py sub 0.3 0.2    # 0.1, точная десятичная разность
```

[Использование и контракт](docs/usage.ru.md) · [Эксплуатация](docs/operations.ru.md)

Проверки текущей задачи вычитания выполняются отдельно:

```sh
python -S -m unittest discover -s tests -p 'test_subtraction.py' -v
```

Существующие требования сложения:

```sh
python -m unittest discover -s tests -p 'test_task.py' -v
```

Полный набор кандидата после интеграции:

```sh
python -m unittest discover -s tests -v
```

Поставка — автономный `calc.pyz`, исполняемый через `python calc.pyz`. Он требует Python, но не исходное рабочее дерево.

Для изолированного запуска Python в среде со сторонними startup-пакетами тестовый helper поддерживает `CALC_CMD_JSON`: задайте JSON-массив фактической команды, например `["/usr/bin/python3", "-S", "/absolute/path/to/calc.py"]`. Укажите действительный Python и путь вашей установки; ожидаемые результаты тестов от этого не меняются.
