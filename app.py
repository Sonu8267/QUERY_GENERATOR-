import streamlit as st
from query_generator import generate_sql

st.set_page_config(page_title="AI Query Generator")

st.title("AI Query Generator")
st.write("Convert natural language into SQL queries")

user_input = st.text_area(
    "Enter your question",
    height=150
)

if st.button("Generate SQL Query"):

    if user_input.strip():

        query = generate_sql(user_input)

        st.subheader("Generated Query")

        st.code(query, language="sql")

    else:
        st.warning("Please enter a question.")
        