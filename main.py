import sqlite3
import pandas as pd

from llm_helper import generate_sql


# User question
question = "Show top selling products"

# Generate SQL using Gemini
sql_query = generate_sql(question)

print("\nGENERATED SQL QUERY:\n")
print(sql_query)

print("\n" + "="*50 + "\n")


# Connect database
conn = sqlite3.connect("sales.db")

try:

    # Execute generated SQL
    df = pd.read_sql_query(sql_query, conn)

    print("QUERY RESULT:\n")
    print(df)

except Exception as e:

    print("ERROR EXECUTING SQL:")
    print(e)

finally:

    conn.close()