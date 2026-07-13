import re
from typing import List, Dict


def process_bank_search(data: List[Dict[str, str]], search: str) -> List[Dict[str, str]]:
    '''Ищет транзакции, содержащие строку поиска в описании.'''

    if not data or not search:
        return []

    pattern = re.compile(search, re.IGNORECASE)

    result = []
    for item in data:
        description = item.get("description", "")

        matches = list(pattern.finditer(description))

        if matches:
            result.append(item)

    return result


def process_bank_operations(data: List[Dict[str, str]], categories: List[str]) -> Dict[str, int]:
    '''Подсчитывает количество операций в каждой категории'''

    if not data or not categories:
        return {category: 0 for category in categories}

    result = {category: 0 for category in categories}

    for item in data:
        description = item.get("description", "")

        for category in categories:
            pattern = re.compile(r'\b' + category + r'\b', re.IGNORECASE)
            result[category] += len(pattern.findall(description))

    return result