# law (Python starter)

Минимальный стартовый каркас Python-проекта.

## Структура

- `src/law/` — исходный код пакета.
- `tests/` — автотесты (`pytest`).
- `pyproject.toml` — зависимости, метаданные и настройки инструментов.

## Быстрый старт

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
pytest
```

## Пример использования

```bash
python -m law
```

Ожидаемый вывод:

```text
Hello from law!
```
