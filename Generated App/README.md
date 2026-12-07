# HMSP showcase (Django)

The 22 requirements of the v4 SRS as a small web app, styled after Upwork. Django templates and one CSS file.

**Showcase only:** no real security, payments are simulated. Do not enter real personal data.

## Run

```powershell
python manage.py runserver
```

Run it from this folder (`pip install -r requirements.txt` first if Django is missing). The database and demo data
are created on first start. Delete `db.sqlite3` to reset. Tests: `python manage.py test market`.

## Demo accounts

The password of `admin` is `admin`; every other account uses `demo`.

| Username | Role |
|---|---|
| `sara` | Customer, with an open request that already has two quotations |
| `omar`, `youssef` | Plumbing technicians |
| `hany` | Technician waiting for approval |
| `admin` | Administrator |

The login page has one-click buttons for `sara`, `omar` and `admin`.

Demo route: Customer accepts a quotation → Technician moves the booking to Completed → Customer pays and reviews.
A card ending in `0002` is declined. "Simulate leak sensor" posts a plumbing request.

## Put it on Vercel

Live at https://hmsp-demo.vercel.app. Either push the repository, import it in Vercel and set **Root Directory** to `Generated App`, or run this from this
folder:

```powershell
npx vercel
```

Vercel detects Django from `manage.py`; no `vercel.json` is needed.

**Data does not last on Vercel.** The database lives in `/tmp`, so new requests and accounts disappear when the server
restarts, and two servers running at once each have their own copy. The demo accounts always come back. For lasting
data, connect a Postgres database.

## Not built

Arabic pages (NFR-09).
