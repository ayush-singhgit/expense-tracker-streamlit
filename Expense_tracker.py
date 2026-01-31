import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

if 'expenses' not in st.session_state:
    st.session_state['expenses'] = pd.DataFrame(columns=['Date', 'Category', 'Amount', 'Description'])

def add_expenses(date, category, amount, description):
    new_row = pd.DataFrame({ 'Date': [date],'Category': [category],'Amount': [amount],'Description': [description]})
    st.session_state.expenses = pd.concat([st.session_state.expenses, new_row], ignore_index=True)

def load_expenses():
    uploaded_file = st.file_uploader("Choose a CSV file", type=['csv'])
    if uploaded_file is not None:
        st.session_state.expenses = pd.read_csv(uploaded_file)
        st.success("Expenses loaded successfully!")

def save_expenses():
    st.session_state.expenses.to_csv('expenses.csv', index=False)
    st.success('Expenses saved successfully!')

def visualize():
    if not st.session_state.expenses.empty:
        fig, ax = plt.subplots()
        sns.barplot(data=st.session_state.expenses, x='Category', y='Amount', ax=ax)
        plt.xticks(rotation=45)
        st.pyplot(fig)
    else:
        st.error('No expenses to visualize.')

st.title('Expense Tracker By Ayush Singh')

with st.sidebar:
    st.header('Add Expenses')
    date = st.date_input('Date')
    category = st.selectbox('Category', ["Food", 'Medicine', 'Utilities', 'Transport', 'Others'])
    amount = st.number_input('Amount', min_value=0.0, format='%.2f')
    description = st.text_input('Description')

    if st.button('Add Expense'):
        add_expenses(date, category, amount, description)
        st.success('Expense added successfully!')
    st.header('File Operations')
    if st.button("Save Expenses"):
        save_expenses()
    st.header("Load Expenses")
    load_expenses()
st.header('Expenses')
st.dataframe(st.session_state.expenses)
st.header('Visualization')
if st.button("Visualize Expenses"):
    visualize()
