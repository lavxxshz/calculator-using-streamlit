import streamlit as st 

a = st.number_input("Enter first digit")
b = st.number_input("Enter second digit")

op = st.text_input("enter opration")

if st.button("calculate"):
    if op == "+":
        st.write("Result",a + b)
    elif op == "-":
        st.write("Result",a - b)
    elif op == "*" :
        st.write("Result",a * b)
    elif op == "/":
        st.write("Result",a / b)
    else:
        st.write("plz input correct operation")

