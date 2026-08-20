def filter_by_state(list_dicts: list[dict], state: str = "EXECUTED") -> list[dict]:
        """Функция фильтрует список словарей по ключу state"""
        filtered = []
        for item in list_dicts:
            if item.get("state") == state:
                filtered.append(item)
        return filtered


