# Отображение и поиск данных в Django
Практическое занятие: млекопитающие, птицы, дополнительное задание (вариант 2, музей экспонатов). Списки находятся в памяти, не в базе данных. Данные экспонатов учебные.

## Запуск (Linux)
В каталоге с manage.py:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Открыть http://127.0.0.1:8000/ в браузере.

Страницы: /mammals/, /birds/, /paintings/, /sculptures/, /exhibits/.
Пустой запрос показывает весь список. Поиск выполняется в Django.

Если репозиторий нужен только для отчёта, загрузите исходные файлы в GitHub; запуск сервера для загрузки не обязателен. GitHub Pages не запускает Django.
