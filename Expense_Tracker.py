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
categories =  ["Food 🍔", "Travel 🚗", "Shopping 🛍️", "Bills 💡", "Entertainment 🎬", "Other"]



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
if ((60/total)*100>=budget):
    pass










#To store submit button
click = st.button("Submit") 
if click: #This block of code is to be excuted when user clicks on submit at the end
    pass



    

