# Шаблоны Django и API

Python 3.12 или 3.13. Из папки с manage.py:

```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py makemigrations catalog
python manage.py migrate
python manage.py runserver
```

Библиотека: http://127.0.0.1:8000/books/ (детальная страница /books/1/).
Практика 2: http://127.0.0.1:8000/dogs/ — введите african, chow, dingo.

В отдельном терминале с активным окружением:

```powershell
python practice_1.py
python practice_3.py
```

Практика 3: команда хранится в памяти до выхода, правда надо именно каждый раз по имени называть; бой сравнивает сумму базовых характеристик. Поиск производится в команде. Для API необходим интернет; при сетевом сбое запрос повторяется до трёх раз. Данные не подменяются вымышленными.

Задачи 1–3 сохранены из исходного проекта; задачи 4–5 используют существующий CSS, фильтр и наследование. Проверены синтаксис Python и отдельные функции с имитацией API. Живые запросы и запуск Django в среде подготовки не проверены.
