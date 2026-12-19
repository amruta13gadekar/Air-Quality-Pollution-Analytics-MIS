# Air Quality Pollution Analytics MIS: explanation guide


## 1. Say this first (30 seconds)
"This is a web application for air quality. A user registers and logs in. On the Add reading page they
enter the city, the date and pollutant values. The system checks the input, calculates the Air Quality Index
with the CPCB formula, shows the category and advice, and saves the reading in MySQL. The dashboard reads the
same database, so the new reading appears there. It uses Python Flask for the back end, MySQL for the database
and HTML with Bootstrap for the pages. There is no AI or prediction, only a fixed formula."

## 2. What happens when you press "Calculate and save"
1. add.html sends the form to /add (app.py, function add).
2. app.py checks every field (clean_name, clean_values). A wrong value shows a red message and nothing is saved.
3. aqi.py calculates a sub-index for each pollutant, and the AQI is the largest one.
4. db.py saves the reading in two tables in one step: readings, and aqi_daily_records.
5. The browser goes to /result/<id> (function result), which shows the AQI, the working and the advice.
6. The dashboard (function dashboard) runs SELECT queries on the tables, so the new reading is counted.

## 3. Which file does what
| File | Job |
| --- | --- |
| backend/app.py | Every page, the login, the input rules |
| backend/aqi.py | Breakpoint numbers, sub-index formula, categories, advice |
| backend/db.py | Connection to MySQL, and two helpers: query (read) and run_steps (save) |
| backend/setup_database.py | Creates the users and readings tables |
| frontend/templates/*.html | The pages. base.html is the menu and layout shared by all pages |
| frontend/templates/_scene.html | The cartoon town (factory smoke, car, sky). Its colours come from aqi.py, function sky |
| frontend/static/style.css | Colours, sizes and the smoke and car animation. Bootstrap does the rest |
| datasets/ | Notes about the three imported tables, and a place for your original CSV files |

## 4. If the examiner says "change this" (where to do it)
| Request | What to change |
| --- | --- |
| Allow 4 digits instead of 3 | app.py: the VALUE line. add.html: the pattern in the input boxes |
| Change how the sky looks for each AQI band | backend/aqi.py: the SKIES list (the home page slider has the same list in its script) |
| Change AQI colours or names | aqi.py: the CATEGORIES list |
| Change a breakpoint number | aqi.py: BREAKPOINTS |
| Change the advice text | aqi.py: ADVICE |
| Change the password rule | app.py, function register: the line that checks len(password) |
| Add a new pollutant, for example NH3 | aqi.py: add it to FIELDS and BREAKPOINTS. MySQL: ALTER TABLE readings ADD nh3 DECIMAL(5,2); (the form and the saving are built from FIELDS, so nothing else changes) |
| Add a "State" box | add.html: one more input. app.py, function add: read it. MySQL: add a state column to readings |
| Show 10 cities instead of 5 | app.py, function dashboard: LIMIT 5 in the SQL query |
| Show the cleanest cities | app.py, function dashboard: change ORDER BY average DESC to ASC |
| Change the project name | frontend/templates/base.html and home.html |
| Change the port | .env: add APP_PORT=5200 |

## 5. Questions you may be asked
**What is AQI?** A number from 0 to 500 that tells how clean or polluted the air is. Higher is worse.

**How is it calculated?** Each pollutant gets a sub-index by linear interpolation inside its band. The AQI is the highest sub-index. At least 3 pollutants are needed, and one must be PM2.5 or PM10. This is the CPCB method.

**Why the highest and not the average?** One bad pollutant is enough to make the air unhealthy. An average would hide it.

**Where does the data come from?** Your three imported tables came from the Indian government open data (CSV files imported into MySQL). New readings are typed by the user.

**How does the dashboard stay up to date?** It reads MySQL every time the page opens. Nothing is stored in the page.

**How are passwords kept safe?** They are stored as a hash (generate_password_hash), never as plain text.

**What is SQL injection and how do you avoid it?** Putting SQL commands inside an input box. All queries use %s placeholders, so MySQL treats the input only as data.

**Why check the input on the page and again on the server?** The page check helps the user at once. The server check is the real protection, because the page check can be bypassed.

**What is a session?** After login, the server puts your user id in a signed cookie. Each page checks it, so only logged-in users can open the dashboard.

**Why are two tables written when saving?** readings keeps every detail. aqi_daily_records is the table the dashboard uses, so the new AQI joins the rest of the data. They are saved together, so either both are saved or neither.

**What are the limits of the project?** It is a local academic prototype. The AQI is calculated from typed values, so it is not an official CPCB reading. It does not predict. There is no admin role, and a public version would need more security (CSRF protection, HTTPS).

**What would you add next?** A city comparison and correlation page, a chart, an admin who can approve readings.
