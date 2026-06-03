def log(filename=None):
    """Декоратор для логирования выполнения функции."""

    def decorator(func):
        def wrapper(*args, **kwargs):
            try:
                result = func(*args, **kwargs)
                message = f"{func.__name__} ok\n"
                if filename:
                    with open(filename, "a", encoding="utf-8") as f:
                        f.write(message)
                else:
                    print(message, end="")

                return result

            except Exception as e:
                # Получаем тип ошибки
                error_type = type(e).__name__

                message = f"{func.__name__} error: {error_type}. Inputs: {args}, {kwargs}\n"

                if filename:
                    with open(filename, "a", encoding="utf-8") as f:
                        f.write(message)
                else:
                    print(message, end="")

                raise

        return wrapper

    return decorator
