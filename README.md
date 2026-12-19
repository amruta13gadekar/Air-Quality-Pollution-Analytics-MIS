# Air Quality Pollution Analytics MIS

A small Flask + MySQL web project. You register, log in, add an air quality reading by hand, and see its AQI (Air Quality Index), category and advice. Every reading is saved in the database and shown on the dashboard.

```
frontend/   HTML pages (templates) and CSS, images, Bootstrap (static)
backend/    Python: app.py (pages), aqi.py (AQI formula), db.py (MySQL), setup_database.py
datasets/   Notes about the three imported tables, and a place for your CSV files
EXPLAIN.md  How the code works and what to say to the evaluator
```

## What it is used for
- A city office or a school can record an air reading and get the AQI and advice at once.
- All saved readings are kept in one MySQL database, so they can be seen together on the dashboard.
- The dashboard shows the latest AQI, the average AQI of all records, and the 5 most polluted cities.

## Run it (Windows, Command Prompt). Type each line one at a time.
Your MySQL tables `air_quality_records`, `aqi_daily_records` and `aqi_hourly_records` must already be imported in the database `air_quality_mis`. This project never drops or re-imports them. It only adds two new tables, `users` and `readings`.

```
cd backend
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
copy .env.example .env
notepad .env
python setup_database.py
python check_database.py
python app.py
```
In Notepad, write your own MySQL password after `DB_PASSWORD=`, then save. Open http://127.0.0.1:5100 in the browser.

Next time, you only need: `cd backend`, `venv\Scripts\activate`, `python app.py`.

## Notes
- The AQI uses the CPCB method (sub-index for each pollutant, the highest one is the AQI). A value typed by hand is not an official CPCB reading.
- Never share your `.env` file. It has your password.
- Tests: `cd backend`, then `python -m unittest discover tests`.
