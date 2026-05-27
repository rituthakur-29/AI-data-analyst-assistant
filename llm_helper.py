from google import genai
from dotenv import load_dotenv
import os

# Load .env variables
load_dotenv()

# Create Gemini client
client = genai.Client(api_key=os.getenv("AIzaSyD_lLSI3PpXd_3GnrgJ-1jpDK1j7BaS-PI"))


def generate_sql(user_question):

    prompt = f"""
    You are an expert SQL generator.

    Convert the user's question into a valid SQLite SQL query.

    Database schema:

    customers(
        customer_id,
        customer_name,
        city
    )

    products(
        product_id,
        product_name,
        category,
        price
    )

    orders(
        order_id,
        customer_id,
        product_id,
        quantity,
        order_date
    )

    Rules:
    - Return ONLY SQL query
    - Do not explain anything
    - SQLite compatible syntax only
    - Use JOINs where required
    - Always include meaningful column aliases
    - If user asks for highest sales, revenue, top category, or best performance, include BOTH the entity name and calculated metric value
    - Use SUM(quantity * price) for revenue calculations
    - Always include calculated values for analytical questions
    - Always use ORDER BY for ranking questions
    - Use LIMIT 1 when asking highest or lowest

    User Question:
    {user_question}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    sql_query = response.text

    # Remove markdown formatting
    sql_query = sql_query.replace("```sql", "")
    sql_query = sql_query.replace("```", "")
    sql_query = sql_query.strip()

    # Keep only actual SQL query
    select_index = sql_query.upper().find("SELECT")

    if select_index != -1:
        sql_query = sql_query[select_index:]

    return sql_query