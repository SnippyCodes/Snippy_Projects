"""
Note - To run the code use "streamlit run Expense_Tracker.py"
Track - 1.Salary 
        2.Recognizing Money Flow (Using different categories to choose from )
        3.Add any another expenses? (Yes or No)





"""

import streamlit as st
#Title and sub title
st.title("MoneyTracker")
total = st.number_input("Monthly income?")
categories = ["Food 🍔", "Travel 🚗", "Shopping 🛍️", "Bills 💡", "Entertainment 🎬", "Other"]
#Dropdown Menu for selecting category of spent money
cate_1=st.checkbox("Select One",categories)
money_1 = st.number_input("Enter the amount spent")
#Asks user if there's anything more to add in expense 
ye = st.checkbox("Did you spent on anything else?")
if ye:
    cate_1_sub =st.selectbox("Select One",categories)
    spent_1= st.number_input(f'Enter the money spent on {cate_1_sub}')










#To store submit button
click = st.button("Submit") 
if click: #This block of code is to be excuted when user clicks on submit at the end
    pass



    

