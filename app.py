import streamlit as st
from src.sql_generator import generate_sql

st.set_page_config(
    page_title="AI SQL Generator",
    page_icon="🗄️"
)

st.title("🗄️ AI SQL Generator")

st.write(
    "Convert plain English into SQL queries."
)

query = st.text_area(
    "Enter your requirement",
    placeholder="Show all employees with salary greater than 50000"
)

if st.button("Generate SQL"):

    if query:

        sql = generate_sql(query)

        st.subheader("Generated SQL")

        st.code(sql, language="sql")

    else:

        st.warning("Please enter a query.")