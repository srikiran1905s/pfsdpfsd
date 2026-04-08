# WellNest Django Port

This folder contains a Django HTML/CSS/JS conversion of the original React app while preserving the same route structure and UI direction.

## Routes

- /
- /login/
- /signup/
- /role-select/
- /dashboard/
- /checkin/
- /journey/
- /family/
- /family-view/
- /sanctuary/
- /reports/
- /settings/

## Run

1. `cd django_port`
2. `python -m pip install -r requirements.txt`
3. `python manage.py migrate`
4. `python manage.py runserver`

Open http://127.0.0.1:8000/
