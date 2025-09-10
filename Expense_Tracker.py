"""
Note - To run the code use streamlit run Expense_tracker.py

"""

import streamlit as st
#Title and sub title
st.title("MoneyTracker")
st.number_input("", min_value=10)

#Dropdown Menu for selecting category of spent money
st.selectbox("Select One", ["Food 🍔", "Travel 🚗", "Shopping 🛍️", "Bills 💡", "Entertainment 🎬", "Other"])
st.button("Submit")
    

