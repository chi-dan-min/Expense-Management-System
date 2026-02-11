import streamlit as st
from datetime import datetime
import requests

API_URL = "http://localhost:8000"

def add_update_tab():
    selected_date = st.date_input("Enter Date", datetime(2024, 8, 1), label_visibility="collapsed")

    try:
        response = requests.get(f"{API_URL}/expenses/{selected_date}")
        if response.status_code == 200:
            existing_expense = response.json()
        else:
            existing_expense = []
    except:
        st.error("Không thể kết nối đến server API")
        existing_expense = []

    categories = ["Rent", "Food", "Shopping", "Entertainment", "Other"]

    with st.form(key="expense_form"):
        h_col1, h_col2, h_col3 = st.columns(3)
        h_col1.write("**Amount**")
        h_col2.write("**Category**")
        h_col3.write("**Notes**")

        expenses = []

        for i in range(5):
            col1, col2, col3 = st.columns(3)

            if i < len(existing_expense):
                amount = float(existing_expense[i].get('amount', 0.0))
                category = existing_expense[i].get('category', 'Shopping')
                notes = existing_expense[i].get('notes', '')
            else:
                amount = 0.0
                category = 'Shopping'
                notes = ''

            with col1:
                amount_input = st.number_input("Amount", min_value=0.0, step=1.0, value=amount, key=f"amount_{selected_date}_{i}",
                                      label_visibility="collapsed")
            with col2:
                category_input = st.selectbox("Category", options=categories, index=categories.index(category), key=f"category_{selected_date}_{i}",
                                   label_visibility="collapsed")
            with col3:
                notes_input = st.text_input("Notes", value=notes, key=f"notes_{selected_date}_{i}", label_visibility="collapsed")

            expenses.append({
                'amount':amount_input,
                'category':category_input,
                'notes':notes_input
            })

        submit_button = st.form_submit_button()

        if submit_button:
            filtered_expense = [expense  for expense in expenses if expense['amount'] > 0]
            response = requests.post(f"{API_URL}/expenses/{selected_date}", json=filtered_expense)
            if response.status_code == 200:
                st.success("Expenses updated successfully")
            else:
                st.error("Failed to update expenses")