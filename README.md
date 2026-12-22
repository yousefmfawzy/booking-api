# Little Lemon bookings

Practice project from the Meta Back-End Developer certificate. A small Django site for a fictional restaurant: pages for the menu, a form to book a
table, and a page that shows all bookings as JSON.
[littlelemon](https://github.com/yousefmfawzy/littlelemon) is the later version with a REST API.

## Run it

You need Python 3.12.

```bash
git clone https://github.com/yousefmfawzy/booking-api.git
cd booking-api
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

It uses SQLite by default. For MySQL, install `mysqlclient` and set `DB_NAME`, `DB_USER` and
`DB_PASSWORD`.

| Page | Purpose |
|---|---|
| `/` , `/about/` | Start and about pages |
| `/menu/`, `/menu_item/<id>/` | Menu; add items in the admin at `/admin/`. An item named Bruschetta, Greek salad, Grilled fish or Lemon dessert gets a picture |
| `/book/` | Book a table |
| `/bookings/` | All bookings |

## Tests

```bash
python manage.py test
```

They cover the booking form, the bookings page and the menu item page.
