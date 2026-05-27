from llm_helper import generate_sql

question = "Show top selling products"

sql_query = generate_sql(question)

print(sql_query)