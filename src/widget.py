from masks import get_mask_account, get_mask_card_number


def mask_account_card(account_card: str) -> str:
    """принимает на вход тип и номер карты или счета и возвращает  строку с замаскированным номером"""
    parts = account_card.split()
    number = parts[-1]
    name = " ".join(parts[:-1])

    if name.lower() == "счет":
        masked_number = get_mask_account(number)
    else:
        masked_number = get_mask_card_number(number)

    return f"{name} {masked_number}"


from datetime import datetime


def get_date(timestamp: str) -> str:
    """Преобразует строку с меткой времени в формат 'ДД.ММ.ГГГГ'"""
    correct_date = datetime.strptime(timestamp, "%Y-%m-%dT%H:%M:%S.%f").strftime("%d.%m.%Y")
    return correct_date
