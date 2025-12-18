# Delivery Database Backend

Flask + Python backend для управління базою даних системи доставки з архітектурою Controllers → Services → DAOs → Domain.

## Структура проекту

```
lab4/
├── app.py                      # Точка входу в додаток
├── setup.py                    # Налаштування пакету
├── requirements.txt            # Залежності Python
├── data.sql                    # SQL скрипт для ініціалізації БД
├── config/
│   └── app.yml.example         # Приклад конфігурації
└── my_project/
    ├── __init__.py             # Flask application factory
    ├── domain/
    │   └── __init__.py         # Domain models (DTOs)
    ├── dao/
    │   ├── general_dao.py      # Базовий DAO клас
    │   └── *_dao.py            # DAO для кожної таблиці
    ├── service/
    │   └── *_service.py        # Сервіси бізнес-логіки
    ├── route/
    │   └── *_route.py          # REST API контролери
    └── utils/
        └── db_config.py        # Утиліта для підключення до БД
```

## Встановлення

### 1. Створіть віртуальне середовище

```bash
python -m venv venv
venv\Scripts\activate
```

### 2. Встановіть залежності

```bash
pip install -r requirements.txt
```

### 3. Налаштуйте базу даних

1. Створіть файл `config/app.yml` на основі `config/app.yml.example`:

```yaml
database:
  host: localhost
  port: 3306
  user: root
  password: your_password_here
  database: delivery_db

app:
  host: 0.0.0.0
  port: 5000
  debug: true
```

2. Виконайте SQL скрипт для створення БД:

```bash
mysql -u root -p < data.sql
```

### 4. Запустіть сервер

```bash
python app.py
```

Сервер буде доступний за адресою: `http://localhost:5000`

## API Endpoints

### Cities (Міста)
- `GET /api/cities` - отримати всі міста
- `GET /api/cities/<id>` - отримати місто за ID
- `POST /api/cities` - створити нове місто
- `PUT /api/cities/<id>` - оновити місто
- `DELETE /api/cities/<id>` - видалити місто

### Viddilennia (Відділення)
- `GET /api/viddilennia` - отримати всі відділення
- `GET /api/viddilennia/<id>` - отримати відділення за ID
- `POST /api/viddilennia` - створити нове відділення
- `PUT /api/viddilennia/<id>` - оновити відділення
- `DELETE /api/viddilennia/<id>` - видалити відділення
- **`GET /api/viddilennia/by-city/<city_id>`** - отримати відділення за містом (M:1)

### Korystuvachi (Користувачі)
- `GET /api/korystuvachi` - отримати всіх користувачів
- `GET /api/korystuvachi/<id>` - отримати користувача за ID
- `POST /api/korystuvachi` - створити нового користувача
- `PUT /api/korystuvachi/<id>` - оновити користувача
- `DELETE /api/korystuvachi/<id>` - видалити користувача

### Posylky Types (Типи посилок)
- `GET /api/posylky-types` - отримати всі типи
- `GET /api/posylky-types/<id>` - отримати тип за ID
- `POST /api/posylky-types` - створити новий тип
- `PUT /api/posylky-types/<id>` - оновити тип
- `DELETE /api/posylky-types/<id>` - видалити тип

### Posylky (Посилки)
- `GET /api/posylky` - отримати всі посилки
- `GET /api/posylky/<id>` - отримати посилку за ID
- `POST /api/posylky` - створити нову посилку
- `PUT /api/posylky/<id>` - оновити посилку
- `DELETE /api/posylky/<id>` - видалити посилку
- **`GET /api/posylky/by-sender/<sender_id>`** - отримати посилки за відправником (M:1)
- **`GET /api/posylky/by-receiver/<receiver_id>`** - отримати посилки за отримувачем (M:1)
- **`GET /api/posylky/by-type/<type_id>`** - отримати посилки за типом (M:1)

### Kureri (Кур'єри)
- `GET /api/kureri` - отримати всіх кур'єрів
- `GET /api/kureri/<id>` - отримати кур'єра за ID
- `POST /api/kureri` - створити нового кур'єра
- `PUT /api/kureri/<id>` - оновити кур'єра
- `DELETE /api/kureri/<id>` - видалити кур'єра

### Operatori (Оператори)
- `GET /api/operatori` - отримати всіх операторів
- `GET /api/operatori/<id>` - отримати оператора за ID
- `POST /api/operatori` - створити нового оператора
- `PUT /api/operatori/<id>` - оновити оператора
- `DELETE /api/operatori/<id>` - видалити оператора
- **`GET /api/operatori/by-viddilennia/<viddilennia_id>`** - отримати операторів за відділенням (M:1)

### Dostavky (Доставки)
- `GET /api/dostavky` - отримати всі доставки
- `GET /api/dostavky/<id>` - отримати доставку за ID
- `POST /api/dostavky` - створити нову доставку
- `PUT /api/dostavky/<id>` - оновити доставку
- `DELETE /api/dostavky/<id>` - видалити доставку
- **`GET /api/dostavky/packages-by-courier/<courier_id>`** - отримати посилки за кур'єром (M:M)

### History (Історія посилок)
- `GET /api/history` - отримати всю історію
- `GET /api/history/<id>` - отримати запис історії за ID
- `POST /api/history` - створити новий запис
- `PUT /api/history/<id>` - оновити запис
- `DELETE /api/history/<id>` - видалити запис
- **`GET /api/history/packages-by-office/<office_id>`** - отримати посилки за відділенням (M:M)

### Platezhi (Платежі)
- `GET /api/platezhi` - отримати всі платежі
- `GET /api/platezhi/<id>` - отримати платіж за ID
- `POST /api/platezhi` - створити новий платіж
- `PUT /api/platezhi/<id>` - оновити платіж
- `DELETE /api/platezhi/<id>` - видалити платіж

## Приклади запитів для Postman

### Отримати всі міста
```
GET http://localhost:5000/api/cities
```

### Створити нове місто
```
POST http://localhost:5000/api/cities
Content-Type: application/json

{
  "id_city": 16,
  "city_name": "Zaporizhzhia",
  "region": "Zaporizka"
}
```

### Оновити місто
```
PUT http://localhost:5000/api/cities/16
Content-Type: application/json

{
  "city_name": "Zaporizhzhia Updated",
  "region": "Zaporizka"
}
```

### Видалити місто
```
DELETE http://localhost:5000/api/cities/16
```

### Отримати відділення за містом (M:1)
```
GET http://localhost:5000/api/viddilennia/by-city/1
```

### Отримати посилки кур'єра (M:M)
```
GET http://localhost:5000/api/dostavky/packages-by-courier/1
```

### Отримати посилки по відділенню (M:M)
```
GET http://localhost:5000/api/history/packages-by-office/1
```

## Тестування

Рекомендується використовувати Postman для тестування всіх endpoint'ів:

1. **CRUD операції** - тестування для всіх сутностей
2. **M:1 зв'язки** - відділення→міста, оператори→відділення, посилки→користувачі
3. **M:M зв'язки** - посилки↔кур'єри (через dostavky), посилки↔відділення (через history)

## Архітектура

### Domain Layer (DTOs)
Містить dataclass об'єкти, які представляють сутності БД з методами для конвертації між БД та JSON.

### DAO Layer
Відповідає за всі операції з базою даних. Базовий клас `GeneralDAO` надає стандартні CRUD операції.

### Service Layer
Містить бізнес-логіку та служить проміжним шаром між контролерами та DAO.

### Route Layer (Controllers)
Flask Blueprint'и, які обробляють HTTP запити та повертають JSON відповіді.

## Примітки

- Всі дати повертаються у форматі ISO (YYYY-MM-DD)
- Усі endpoint'и повертають JSON
- Коди помилок: 200 (OK), 201 (Created), 204 (No Content), 400 (Bad Request), 404 (Not Found), 500 (Internal Server Error)
