# Швидкий старт / Quick Start

## Крок 1: Встановлення залежностей

```bash
cd "d:/univer/2 курс - 1 семестр/database/lab4"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Крок 2: Налаштування бази даних

### Відредагуйте `config/app.yml` (скопіюйте з app.yml.example):

```yaml
database:
  host: localhost
  port: 3306
  user: root
  password: ВАШ_ПАРОЛЬ_MYSQL  # <-- Змініть це!
  database: delivery_db
```

### Ініціалізуйте базу даних:

```bash
mysql -u root -p < data.sql
```

## Крок 3: Запуск сервера

```bash
python app.py
```

Сервер запуститься на `http://localhost:5000`

## Крок 4: Тестування в Postman

1. Відкрийте Postman
2. Імпортуйте `Postman_Collection.json`
3. Тестуйте endpoints!

## Швидкі тести

### Перевірте чи працює:
```
GET http://localhost:5000/health
```

### Отримайте всі міста:
```
GET http://localhost:5000/api/cities
```

### M:1 зв'язок - відділення за містом:
```
GET http://localhost:5000/api/viddilennia/by-city/1
```

### M:M зв'язок - посилки кур'єра:
```
GET http://localhost:5000/api/dostavky/packages-by-courier/1
```

## Усі endpoints

Детальну документацію дивіться в `README.md`

### API Base URL
```
http://localhost:5000/api
```

### Entities
- `/cities` - Міста
- `/viddilennia` - Відділення
- `/korystuvachi` - Користувачі
- `/posylky-types` - Типи посилок
- `/posylky` - Посилки
- `/kureri` - Кур'єри
- `/operatori` - Оператори
- `/dostavky` - Доставки
- `/history` - Історія
- `/platezhi` - Платежі

## Структура запиту (Create/Update)

### Приклад створення міста:
```json
POST http://localhost:5000/api/cities
Content-Type: application/json

{
  "id_city": 16,
  "city_name": "Zaporizhzhia",
  "region": "Zaporizka"
}
```

## Помилки?

1. **ModuleNotFoundError**: Активуйте venv (`venv\Scripts\activate`)
2. **Connection refused**: Перевірте MySQL (запущений?)
3. **Access denied**: Перевірте пароль у `config/app.yml`
4. **Database не існує**: Запустіть `data.sql`

Готово! 🚀
