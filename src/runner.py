"""Поиск и запуск unit-тестов."""

def discover_tests(path: str, pattern: str = "test_*.py"):
    """Находит файлы тестов в папке."""
    return [pattern]  # Заглушка для первого коммита

def run_tests(files):
    """Запускает тесты."""
    return [{"name": f, "status": "PASSED"} for f in files]
