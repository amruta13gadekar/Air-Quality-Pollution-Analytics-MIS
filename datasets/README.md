# Datasets

The project reads three tables that you imported into MySQL (database `air_quality_mis`). Keep your original CSV files in this folder so the project is complete. They are not included here.

| Table | What each row is | Main columns |
|---|---|---|
| aqi_daily_records | One city's AQI for one day | record_date, city, no_stations, air_quality, index_value, prominent_pollutant |
| air_quality_records | One pollutant at one station | state, city, station, last_update, pollutant_id, pollutant_min, pollutant_max, pollutant_avg |
| aqi_hourly_records | One station's AQI for each of 24 hours | station_id, city, station_name, record_date, and one column per hour |

The dashboard uses `aqi_daily_records` (average AQI and the 5 most polluted cities). Readings added by hand are saved in `readings` and also as one new row in `aqi_daily_records`.

Never drop or re-import these tables. `backend/setup_database.py` only creates `users` and `readings`.
