# Ex01 Django ORM Web Application

## Aim

Develop a Django application to store and retrieve car inventory data using the
Django Object Relational Mapper (ORM).

## Project details

- Django project: `car_inventory`
- Django app: `cars`
- Database: SQLite (`db.sqlite3`)
- Model: `Car` — make, model, year, color, price, quantity, and creation time
- Templates: `templates/` (shared base template and car inventory pages)

## Setup

Run these commands from the `ORM` project directory.

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Database and server

Create and apply the database migrations, then start Django's development
server:

```bash
python manage.py makemigrations cars
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000/> to view and add cars. To manage inventory in the
Django admin, create an admin account with `python manage.py createsuperuser`
and visit <http://127.0.0.1:8000/admin/>.

For deployment, set `DJANGO_SECRET_KEY` to a secure secret in the environment.
The built-in development key is not suitable for production.

Run the application tests with:

```bash
python manage.py test cars
```

## Result

Car inventory records can be created through the web form or Django admin and
retrieved from the database on the inventory page.
