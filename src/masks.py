def get_mask_card_number(card_number: str) -> str:
    """Принимает на вход номер карты и возвращает ее маску"""

    card_number_str = str(card_number)  # переводим в формат строки
    if len(card_number_str) != 16:  # проверяем длину введенной строки, добавляем выведение ошибки
        raise ValueError("Номер карты должен содержать 16 цифр.")

    card_number_result = f"{card_number_str[:5]} {card_number_str[5:7]} ** **** {card_number_str[-4:]}"
    return card_number_result


def get_mask_account(number_mask_account: str) -> str:
    """Принимает на вход номер счета и возвращает его маску"""

    number_mask_account_str = str(number_mask_account)  # переводим в формат строки
    if len(number_mask_account_str) != 20:
        raise ValueError("Номер счета должен содержать 20 цифр.")

    number_mask_account_result = f"**{number_mask_account_str[-4:]}"
    return number_mask_account_result
