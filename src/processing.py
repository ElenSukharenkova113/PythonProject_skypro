from datetime import datetime


def filter_by_state(list_dicts: list[dict], state: str = "EXECUTED") -> list[dict]:
    """Функция сортирует список словарей по ключу state"""
    filtered = []
    for item in list_dicts:
        if item.get("state") == state:
            filtered.append(item)
    return filtered


def sort_by_date(list_dicts: list[dict], descending: bool = True) -> list[dict]:
    """Функция сортирует список словарей по ключу 'date'"""

    sort_list = sorted(list_dicts, key=lambda x: datetime.fromisoformat(x["date"]), reverse=descending)
    return sort_list
