import psycopg2
import pandas as pd

# Connect to PostgreSQL
conn = psycopg2.connect(
    dbname="bank_churn",
    user="postgres",
    password="your_password",
    host="localhost",
    port="5432"
)

# Load data into Pandas
query = "SELECT * FROM bank_churn;"
df = pd.read_sql(query, conn)

print(df.head())
