import streamlit as st
import sqlite3
import pandas as pd

from llm_helper import generate_sql


# -----------------------------
# PAGE TITLE
# -----------------------------

st.title("AI Data Analyst Assistant")

st.write("Ask business questions in plain English")


# -----------------------------
# USER INPUT
# -----------------------------

user_question = st.text_input(
    "Enter your question:"
)


# -----------------------------
# BUTTON
# -----------------------------

if st.button("Generate Insights"):

    if user_question:

        # Generate SQL
        sql_query = generate_sql(user_question)

        st.subheader("Generated SQL Query")

        st.code(sql_query, language="sql")

        try:

            # Connect database
            conn = sqlite3.connect("sales.db")

            # Execute SQL
            df = pd.read_sql_query(sql_query, conn)

            # Show results
            st.subheader("Query Results")

            st.dataframe(df)

            conn.close()

        except Exception as e:

            st.error(f"Error executing query: {e}")

    else:

        st.warning("Please enter a question")