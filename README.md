 🚢 Titanic Data Engineering Pipeline

📖 Project Overview
This project is a complete **ETL (Extract, Transform, Load) pipeline** built using Python, PostgreSQL, and SQL. It transforms raw, messy Titanic passenger data into a clean, analysis-ready dataset and visualizes the insights in a professional dashboard.

🛠️ Tech Stack
- **Python** (Pandas, Matplotlib, SQLAlchemy)
- **PostgreSQL** (Database)
- **SQL** (Data Analysis)
- **HTML/CSS** (Dashboard)

📂 Pipeline Architecture
1. **Extract:** Loaded raw CSV data into PostgreSQL.
2. **Transform:** Cleaned missing values (filled ages with average, embarked with mode, dropped cabin column).
3. **Load:** Stored cleaned data in a new PostgreSQL table.
4. **Analyze:** Ran SQL queries to identify survival patterns by class, gender, and age.
5. **Visualize:** Generated an automated HTML dashboard with Matplotlib charts.

🖥️ How to Run This Project
1. Clone the repository.
2. Install dependencies: `pip install pandas psycopg2-binary sqlalchemy matplotlib`
3. Set up PostgreSQL and create a database.
4. Run `python load_data.py` to load the CSV.
5. Run `python clean_data.py` to clean the data.
6. Run `python dashboard.py` to generate the HTML report.

📊 Key Insights
- **Overall Survival Rate:** 38.4%
- **1st Class Passengers:** 63% survival (vs 24% in 3rd Class)
- **Women:** 74% survival (vs 19% for Men)
- **Survivors** were on average 2 years younger than non-survivors

📷 Dashboard Preview
*(Take a screenshot of your dashboard and upload it as `dashboard.png` to see it here!)*

👤 Author
Hamna Eesham Waheed**  
Computer Science Student | Aspiring Data Engineer
