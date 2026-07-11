import re

from logger_config import setup_logger

logger = setup_logger("masks")


def mask_card_number(card_number):
    """Маскирует номер карты"""
    logger.info(f"Маскировка карты: {card_number}")

    if not card_number:
        return ""

    clean = re.sub(r"\s", "", card_number)

    if len(clean) < 16:
        logger.warning("Некорректный номер карты")
        return card_number

    masked = f"{clean[:6]}******{clean[-4:]}"
    result = " ".join([masked[i : i + 4] for i in range(0, len(masked), 4)])

    logger.info(f"Результат: {result}")
    return result


def mask_account_number(account_number):
    """Маскирует номер счета"""
    logger.info(f"Маскировка счета: {account_number}")

    if not account_number:
        return ""

    clean = re.sub(r"\s", "", account_number)

    if len(clean) < 4:
        logger.warning("Некорректный номер счета")
        return account_number

    result = f"****{clean[-4:]}"
    logger.info(f"Результат: {result}")
    return result
