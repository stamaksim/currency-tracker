# Currency Tracker API

A Django-based REST API for tracking currency exchange rates against UAH.

The application fetches currency data from the Monobank public API,  
stores historical exchange rates in the database, and provides endpoints to manage tracked currencies and access their rate history.

## Features

- Fetch currency rates from an external API
- Store historical exchange rates
- REST API built with Django REST Framework
- Enable or disable currency monitoring
- View historical rates for a selected currency
- Background rate updates with Celery
- CSV export via Django management command
- Swagger / OpenAPI documentation

## Tech Stack

- Python 3.12+
- Django
- Django REST Framework
- Celery
- Redis
- SQLite (development)
- drf-spectacular

## Project Setup

### 1. Install dependencies

```bash
  uv sync
```
### 2. Apply migrations
 ```bash
  uv run python manage.py migrate
 ```
### 3. Create superuser
```bash
  uv run python manage.py createsuperuser
```

### 4. Run Django development server

```bash
  uv run python manage.py runserver
```
### 5. Run Celery worker

```bash
  uv run celery -A config worker -l info
```
API Documentation
Swagger UI is available at:  
http://127.0.0.1:8000/api/docs/

Available API Endpoints
* GET /api/currencies/ — list tracked currencies with latest rates
* POST /api/currencies/ — add a new currency
* GET /api/currencies/{id}/ — retrieve a currency
* PATCH /api/currencies/{id}/ — update currency state
* DELETE /api/currencies/{id}/ — delete a currency
* GET /api/currencies/{id}/history/ — get historical rates for a currency

Export Latest Rates to CSV

Run the following command:
```bash
  uv run python manage.py export_currency_csv
```
uv run python manage.py export_currency_csv

**Notes**  
The project currently tracks selected currency pairs against UAH:  
USD/UAH  
EUR/UAH  
SQLite is used for local development.  
Redis is required for Celery background task execution.