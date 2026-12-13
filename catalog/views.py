from django.shortcuts import render

# Тестовые данные (в реальном проекте будут из БД)
BOOKS = [
    {
        'id': 1,
        'title': 'Мастер и Маргарита',
        'author': 'Михаил Булгаков',
        'genre': 'Роман',
        'year': 1967,
        'price': 1250.50
    },
    {
        'id': 2,
        'title': 'Война и мир',
        'author': 'Лев Толстой',
        'genre': 'Роман',
        'year': 1869,
        'price': 1500.00
    },
    {
        'id': 3,
        'title': 'Преступление и наказание',
        'author': 'Фёдор Достоевский',
        'genre': 'Роман',
        'year': 1866,
        'price': 950.00
    }
]

def book_list(request):
    """Отображение списка книг"""
    context = {'books': BOOKS}
    return render(request, 'catalog/book_list.html', context)

def book_detail(request, book_id):
    """Отображение информации о книге"""
    book = next((b for b in BOOKS if b['id'] == book_id), None)
    context = {'book': book}
    return render(request, 'catalog/book_detail.html', context)

def dogs(request):
    """Отображает породы собак и фотографии выбранных пород."""
    import requests
    from .dogs import get_breeds, get_dog_image

    query = request.GET.get('breeds', '')
    images, errors, breeds = [], [], []
    try:
        breeds = get_breeds()
    except (requests.RequestException, ValueError):
        errors.append('Не удалось загрузить список пород. Повторите запрос.')
    for breed in dict.fromkeys(query.lower().split(',')):
        breed = breed.strip()
        if not breed:
            continue
        if breed not in breeds:
            errors.append(f'Порода недоступна: {breed}')
            continue
        try:
            images.append({'breed': breed, 'url': get_dog_image(breed)})
        except (requests.RequestException, ValueError):
            errors.append(f'Не удалось загрузить фото: {breed}')
    return render(request, 'catalog/dogs.html', {
        'breeds': breeds, 'images': images, 'errors': errors, 'query': query,
    })
