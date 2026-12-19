import streamlit as st
import sqlite3
import pandas as pd

from database import create_database
from ai_sql import generate_sql

st.set_page_config(
    page_title = "AI SQL CHATBOT",
    page_icon = ""
)

create_database()

st.title("AI SQL CHATBOT")
st.write("Ask questions about employees data using normal English..")
question = st.text_input("Enter your question:")

if st.button("Generate SQL"):

    if question:

        try:
            sql_query = generate_sql(question)

            st.subheader("Generated SQL")
            st.code(sql_query, language="sql")

            cleaned_query = sql_query.strip().rstrip(";")

            if not cleaned_query.lower().startswith("select "):
                st.error("Only SELECT queries are allowed.")

            elif ";" in cleaned_query:
                st.error("Multiple SQL statements are not allowed.")

            else:
                conn = sqlite3.connect("company.db")

                df = pd.read_sql_query(cleaned_query, conn)

                conn.close()

                st.subheader("Query Results")
                st.dataframe(df)

        except Exception as e:
            st.error(f"Error: {e}")

    else:
        st.warning("Please enter a question.")
