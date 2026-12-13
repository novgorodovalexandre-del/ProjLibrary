"""Практика 2: получение пород и фотографий собак."""

from api_client import get_json

API = 'https://dog.ceo/api/'


def get_breeds():
    """Возвращает список пород и подвидов."""
    data = get_json(f'{API}breeds/list/all')['message']
    breeds = []
    for breed, subbreeds in data.items():
        breeds.append(breed)
        for subbreed in subbreeds:
            breeds.append(f'{breed}/{subbreed}')
    return sorted(breeds)


def get_dog_image(breed):
    """Возвращает адрес случайной фотографии указанной породы."""
    return get_json(f'{API}breed/{breed}/images/random')['message']
