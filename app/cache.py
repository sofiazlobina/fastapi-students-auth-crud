import time

# "кэш в памяти" (замена Redis)
_cache = {}


def get_cache(key: str):
    """
    Получить данные из кэша с проверкой TTL
    """
    item = _cache.get(key)

    if not item:
        return None

    value, expire_time = item

    # если срок истёк — удаляем
    if time.time() > expire_time:
        del _cache[key]
        return None

    return value


def set_cache(key: str, value, expire: int = 60):
    """
    Сохранить данные в кэш с TTL
    """
    expire_time = time.time() + expire
    _cache[key] = (value, expire_time)


def delete_cache(key: str):
    """
    Удаление кэша (полезно при DELETE/UPDATE)
    """
    if key in _cache:
        del _cache[key]


def clear_cache():
    """
    Очистка всего кэша (для тестов)
    """
    _cache.clear()