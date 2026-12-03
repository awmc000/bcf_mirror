# bcf mirror

Plain HTML table mirror of BC Ferries schedules, for quicker navigation by frequent users.

## Stack

- Backend: Flask
- Data source: Uses Samuel Pratt's BC Ferries API, falls back to scraping BCF
- Database: SQLite or Postgres
- Frontend: HTML and light CSS only

## Linux setup

```sh
gh repo clone https://github.com/awmc000/bcf_mirror
cd bcf_mirror
python -m venv .venv
source .venv/bin/activate
pip install -r requests.txt
flask run
```
