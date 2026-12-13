"""Практика 1: получение информации о покемонах."""

import requests

from api_client import get_json

API = 'https://pokeapi.co/api/v2/pokemon/'


def get_pokemon_list():
    """Возвращает имена первых двадцати покемонов."""
    data = get_json(API, {'limit': 20})
    return [item['name'] for item in data['results']]


def get_pokemon_info(name):
    """Возвращает характеристики выбранного покемона."""
    return get_json(f'{API}{name.strip().lower()}/')


def show_pokemon(data):
    """Выводит основные характеристики покемона."""
    types = ', '.join(item['type']['name'] for item in data['types'])
    abilities = ', '.join(
        item['ability']['name'] for item in data['abilities']
    )
    print(f"Имя: {data['name']}")
    print(f'Тип: {types}')
    print(f"Вес: {data['weight'] / 10} кг")
    print(f"Рост: {data['height'] / 10} м")
    print(f'Способности: {abilities}')


def main():
    """Запускает первую практику."""
    try:
        for number, name in enumerate(get_pokemon_list(), 1):
            print(f'{number}. {name}')
        name = input('Имя покемона: ')
        show_pokemon(get_pokemon_info(name))
    except (requests.RequestException, ValueError) as error:
        print(f'Не удалось получить данные: {error}')


if __name__ == '__main__':
    main()
