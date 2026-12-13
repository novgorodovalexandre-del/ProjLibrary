"""Получение данных внешних API."""

import requests


def get_json(url, params=None):
    """Возвращает JSON-ответ сервера, повторяя запрос при сетевой ошибке."""
    for attempt in range(3):
        try:
            response = requests.get(url, params=params, timeout=15)
            response.raise_for_status()
            return response.json()
        except (requests.ConnectionError, requests.Timeout,
                requests.exceptions.ChunkedEncodingError):
            if attempt == 2:
                raise
