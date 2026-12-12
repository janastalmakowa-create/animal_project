from django.shortcuts import render
from .models import MAMMALS, BIRDS, PAINTINGS, SCULPTURES


def mammal_list(request):
    query = request.GET.get('search', '').strip()
    filtered = []

    # поиск по названию и месту обитания
    for animal in MAMMALS:
        if (query.lower() in animal.get_name().lower()
                or query.lower() in animal.get_habitat().lower()):
            filtered.append(animal)

    return render(request, 'animals/mammal_list.html', {
        'mammals': filtered, 'search_query': query
    })


def bird_list(request):
    query = request.GET.get('search', '').strip()
    filtered = []

    # поиск по названию и размаху крыльев
    for bird in BIRDS:
        if (query.lower() in bird.get_name().lower()
                or query in str(bird.get_wing_span())):
            filtered.append(bird)

    return render(request, 'animals/bird_list.html', {
        'birds': filtered, 'search_query': query
    })


# поиск по всем полям экспонатов
def find_exhibits(items, query):
    filtered = []
    for item in items:
        text = f'{item.name} {item.kind} {item.details()}'
        if query.lower() in text.lower():
            filtered.append(item)
    return filtered


def painting_list(request):
    query = request.GET.get('search', '').strip()
    items = find_exhibits(PAINTINGS, query)
    rows = []
    for item in items:
        rows.append([item.name, item.artist, item.year, item.style])

    return render(request, 'animals/exhibit_list.html', {
        'title': 'Картины',
        'headers': ['Название', 'Художник', 'Год', 'Стиль'],
        'rows': rows, 'search_query': query
    })


def sculpture_list(request):
    query = request.GET.get('search', '').strip()
    items = find_exhibits(SCULPTURES, query)
    rows = []
    for item in items:
        rows.append([item.name, item.material, item.height])

    return render(request, 'animals/exhibit_list.html', {
        'title': 'Скульптуры',
        'headers': ['Название', 'Материал', 'Высота, см'],
        'rows': rows, 'search_query': query
    })


def exhibit_list(request):
    query = request.GET.get('search', '').strip()
    # объединяем два списка
    items = find_exhibits(PAINTINGS + SCULPTURES, query)
    rows = []
    for item in items:
        rows.append([item.kind, item.name, item.details()])

    return render(request, 'animals/exhibit_list.html', {
        'title': 'Все экспонаты',
        'headers': ['Тип', 'Название', 'Описание'],
        'rows': rows, 'search_query': query
    })
