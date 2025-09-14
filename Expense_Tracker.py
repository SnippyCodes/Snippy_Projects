"""
Note - To run the code use "streamlit run Expense_Tracker.py"
Track - 1.Salary 
        2.Recognizing Money Flow (Using different categories to choose from )
        3.Add any another expenses? (Yes or No)





"""
#To create an easy sleek platform for monthly expenses
import streamlit as st 

#To import date 
from datetime import date

#To save all the data into excel
import os

#To store all the expense data into an excel sheet
import pandas as pd

#Title and sub title
st.title("MoneyTracker")
total = st.number_input("Monthly income?")
categories =  ["Food 🍔", "Travel 🚗", "Shopping 🛍️", "Bills 💡", "Entertainment 🎬", "Other"]


#To store date 
st.write("Todays date is")
data = date.today()
file_name = "Monthly.xlsx"



#Dropdown Menu for selecting category of spent money
cate_1 = st.selectbox("Choose a category", ["Food", "Travel", "Shopping"], key="cate1_sub")
money_1 = st.number_input("Enter the amount spent")


#Asks user if there's anything more to add in expense
ye = st.checkbox("Did you spent on anything else?", categories)


if ye:
    cate_2_sub =st.selectbox("Choose a category", ["Food", "Travel", "Shopping"], key="cate_2_sub")
    spent_1= st.number_input(f'Enter the money spent on {cate_2_sub}')
    
else:
    st.write("Expenses recorded sucessfully")
      

#Sets daily monthly spending target for user
budget = st.number_input("Select your monthly spending target")
print('Your montly budget should be 60-70 percent of your total income!')

#After finishing all the expenses for the day 
submit = st.button("Submit")
if submit:
    new_data = pd.DataFrame([{
        "Date": date.today(),
        "Category": cate_1,   
        "Amount": money_1     
    }])
    st.write("All the data sucessfully recorded")
    st.table(new_data)
    new_data.to_csv(file_name, index=False)
    #if the file exist it add the data next time
    try:
        old = pd.read_excel(file_name)
        app = pd.concat([old, new_data])

    except FileNotFoundError:
        print("Oh no there was no file to be found")
    
    #To save the updated data
    app.to_excel(file_name)





else:
    st.warning("Oh no! there wasn't any data that was saved")
    




    

