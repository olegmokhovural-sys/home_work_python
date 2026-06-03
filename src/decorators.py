def log(filename=None):
    '''Декоратор для логирования выполнения функции.'''


    def decorator(func):
        def wrapper(*args, **kwargs):
            try:
                result = func(*args, **kwargs)
                message = f"{func.__name__} ok\n"
                if filename:
                    with open(filename, 'a', encoding='utf-8') as f:
                        f.write(message)
                else:
                    print(message, end='')

                return result

            except Exception as e:
                # Получаем тип ошибки
                error_type = type(e).__name__

                message = f"{func.__name__} error: {error_type}. Inputs: {args}, {kwargs}\n"

                if filename:
                    with open(filename, 'a', encoding='utf-8') as f:
                        f.write(message)
                else:
                    print(message, end='')

                raise

        return wrapper

    return decorator

@log(filename="mylog.txt")
def my_function(x, y):
    return x + y

my_function(1, 2)  # В файл mylog.txt запишется: my_function ok

@log()
def another_function(a, b):
    return a * b

another_function(3, 4)


@log(filename="error.txt")
def divide(a, b):
    return a / b

divide(10, 0)