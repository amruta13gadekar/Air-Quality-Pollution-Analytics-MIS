"""AQI calculation (CPCB method).

Step 1. For each pollutant find its band in BREAKPOINTS and work out a sub-index:
        sub-index = (I_high - I_low) / (B_high - B_low) * (value - B_low) + I_low
Step 2. AQI = the largest sub-index.   Needs 3 or more pollutants, including PM2.5 or PM10.
To change the formula, change the numbers below.
"""
# (form field, name, unit)
FIELDS = [('pm25', 'PM2.5', 'ug/m3'), ('pm10', 'PM10', 'ug/m3'), ('no2', 'NO2', 'ug/m3'),
          ('so2', 'SO2', 'ug/m3'), ('co', 'CO', 'mg/m3'), ('o3', 'O3', 'ug/m3')]

# AQI range of the six bands (the same for every pollutant)
INDEX_RANGES = [(0, 50), (51, 100), (101, 200), (201, 300), (301, 400), (401, 500)]

# Concentration range (B_low, B_high) of the six bands for each pollutant
BREAKPOINTS = {
    'PM2.5': [(0, 30), (31, 60), (61, 90), (91, 120), (121, 250), (251, 380)],
    'PM10':  [(0, 50), (51, 100), (101, 250), (251, 350), (351, 430), (431, 510)],
    'NO2':   [(0, 40), (41, 80), (81, 180), (181, 280), (281, 400), (401, 520)],
    'SO2':   [(0, 40), (41, 80), (81, 380), (381, 800), (801, 1600), (1601, 2400)],
    'CO':    [(0, 1.0), (1.1, 2.0), (2.1, 10), (10.1, 17), (17.1, 34), (34.1, 51)],
    'O3':    [(0, 50), (51, 100), (101, 168), (169, 208), (209, 748), (749, 999)],
}

# (highest AQI, name, colour)
CATEGORIES = [(50, 'Good', '#00b050'), (100, 'Satisfactory', '#92d050'), (200, 'Moderate', '#f2c200'),
              (300, 'Poor', '#ff8c00'), (400, 'Very Poor', '#e53935'), (500, 'Severe', '#8e1b1b')]

ADVICE = {
    'Good': 'The air is clean. Outdoor activity is fine.',
    'Satisfactory': 'The air is acceptable. Very sensitive people may feel slight discomfort.',
    'Moderate': 'Children, older people and people with asthma should limit long outdoor activity.',
    'Poor': 'Breathing discomfort is likely. Reduce time outdoors and wear a mask.',
    'Very Poor': 'Avoid outdoor exercise. Keep children and older people indoors.',
    'Severe': 'Stay indoors and follow health advisories. See a doctor if breathing is difficult.',
}


def category_of(aqi):
    """Return (name, colour) for an AQI number."""
    for highest, name, colour in CATEGORIES:
        if aqi <= highest:
            return name, colour
    return CATEGORIES[-1][1], CATEGORIES[-1][2]


def sub_index(pollutant, value):
    """Sub-index of one pollutant, with the numbers used (so the page can show the working)."""
    used = int(value * 10 + 0.5) / 10 if pollutant == 'CO' else int(value + 0.5)   # CPCB rounding
    for (b_low, b_high), (i_low, i_high) in zip(BREAKPOINTS[pollutant], INDEX_RANGES):
        if used <= b_high:
            break
    index = (i_high - i_low) / (b_high - b_low) * (used - b_low) + i_low
    return {'index': min(500, int(index + 0.5)), 'used': used, 'b_low': b_low, 'b_high': b_high,
            'i_low': i_low, 'i_high': i_high}


def calculate(values):
    """values = {'PM2.5': 45.5, 'PM10': 80, ...}. Returns the AQI and the working."""
    if len(values) < 3 or not ('PM2.5' in values or 'PM10' in values):
        raise ValueError('Enter at least 3 pollutants, including PM2.5 or PM10.')
    units = {name: unit for _, name, unit in FIELDS}
    rows = []
    for pollutant, value in values.items():
        part = sub_index(pollutant, value)
        category, colour = category_of(part['index'])
        rows.append({'pollutant': pollutant, 'value': value, 'unit': units[pollutant],
                     'category': category, 'colour': colour, **part})
    rows.sort(key=lambda r: -r['index'])
    main = rows[0]                                  # the largest sub-index decides the AQI
    return {'aqi': main['index'], 'category': main['category'], 'colour': main['colour'],
            'main': main['pollutant'], 'advice': ADVICE[main['category']], 'rows': rows}


# (highest AQI, sky colour, haze strength) - used to colour the illustrated sky
SKIES = [(50, '#8fd3f4', 0), (100, '#a9d6e5', 0.08), (200, '#cdd3c4', 0.2),
         (300, '#d9b98a', 0.34), (400, '#b78a73', 0.46), (500, '#8a6a68', 0.58)]


def sky(aqi_value):
    """The sky gets browner and the factory smoke thicker as the AQI rises."""
    for highest, colour, haze in SKIES:
        if aqi_value <= highest:
            break
    return {'colour': colour, 'haze': haze, 'smoke': round(min(0.95, 0.2 + aqi_value / 450), 2)}
