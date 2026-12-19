
"""Shows what is in your database. Changes nothing. Run: python check_database.py"""
from db import query

for table in ('air_quality_records', 'aqi_daily_records', 'aqi_hourly_records', 'users', 'readings'):
    try:
        count = query(f'SELECT COUNT(*) AS n FROM {table}', one=True)['n']
        print(f'{table}: {count} rows')
    except Exception as error:
        print(f'{table}: PROBLEM -> {error}')

print('\nThe columns the dashboard needs in aqi_daily_records:')
try:
    print(query('SELECT record_date, city, aqi_value FROM aqi_daily_records LIMIT 1', one=True))
except Exception as error:
    print('PROBLEM ->', error)
