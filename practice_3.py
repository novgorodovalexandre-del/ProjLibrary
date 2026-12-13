"""Практика 3: менеджер команды покемонов."""

import requests

from practice_1 import get_pokemon_info, show_pokemon


def add_pokemon(team, name):
    """Добавляет покемона, если его ещё нет в команде."""
    data = get_pokemon_info(name)
    name = data['name']
    if name in team:
        print('Покемон уже в команде.')
    else:
        team[name] = data
        print('Покемон добавлен.')


def remove_pokemon(team, name):
    """Удаляет покемона из команды."""
    if team.pop(name, None) is None:
        print('Покемон не найден.')
    else:
        print('Покемон удалён.')


def find_pokemon(team, name):
    """Находит покемона по имени в команде."""
    if name in team:
        show_pokemon(team[name])
    else:
        print('Покемон не найден в команде.')


def power(data):
    """Вычисляет сумму базовых боевых характеристик."""
    return sum(stat['base_stat'] for stat in data['stats'])


def battle(team, first, second):
    """Сравнивает характеристики двух разных покемонов команды."""
    if first == second or first not in team or second not in team:
        print('Выберите двух разных покемонов из команды.')
        return
    a, b = power(team[first]), power(team[second])
    print(f'{first}: {a}; {second}: {b}')
    if a == b:
        print('Ничья!')
    else:
        print('Победитель:', first if a > b else second)


def main():
    """Запускает меню управления командой."""
    team = {}
    while True:
        print('\n1. Добавить\n2. Удалить\n3. Показать команду')
        print('4. Найти\n5. Тренировочный бой\n0. Выход')
        choice = input('Выбор: ').strip()
        try:
            if choice == '0':
                break
            if choice in ('1', '2', '4'):
                name = input('Имя: ').strip().lower()
                if choice == '1':
                    add_pokemon(team, name)
                elif choice == '2':
                    remove_pokemon(team, name)
                else:
                    find_pokemon(team, name)
            elif choice == '3':
                if not team:
                    print('Команда пуста.')
                for data in team.values():
                    show_pokemon(data)
                    print()
            elif choice == '5':
                first = input('Первый: ').strip().lower()
                second = input('Второй: ').strip().lower()
                battle(team, first, second)
            else:
                print('Неизвестная команда.')
        except (requests.RequestException, ValueError) as error:
            print(f'Ошибка получения данных: {error}')


if __name__ == '__main__':
    main()
