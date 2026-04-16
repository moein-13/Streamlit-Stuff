import streamlit as st

st.title("Sample Calculator")
st.divider()

num1 = st.number_input("Enter the first number :", value = None, placeholder="Type a number here")
num2 = st.number_input("Enter the second number :", value = None, placeholder="Type a number here")

operation = st.selectbox("Choose an option :", 
                         ('+', '-', '*', '/'), index = None,
                         placeholder="Select an operation"
                         )

if st.button("Calculate"):
    if operation == '+':
        result = num1 + num2
        st.success(f"Result: {result}")
    elif operation == '-':
        result = num1 - num2
        st.success(f"Result: {result}")
    elif operation == '*':
        result = num1 * num2
        st.success(f"Result: {result}") 
    elif operation == '/':
        if num2 != 0:
            result = num1 / num2
            st.success(f"Result: {result}")
        else:
            st.error("Error: Division by zero is not allowed.")