import streamlit as st
import math

st.title("Scientific Calculator")


operation = st.selectbox(
    "Choose operation",
    ["Addition", "Subtraction", "Multiplication", "Division", "Power",
     "Square Root", "Sine", "Cosine", "Tangent", "Log"]
)
if operation in ["Addition", "Subtraction", "Multiplication", "Division", "Power"]:
    num1 = st.number_input("Enter first number", value=0.0)
    num2 = st.number_input("Enter second number", value=0.0)
else:
    num1 = st.number_input("Enter the number", value=0.0)
if st.button("Calculate"):
    if operation == "Addition":
        st.success(num1 + num2)
    elif operation == "Subtraction":
        st.success(num1 - num2)
    elif operation == "Multiplication":
        st.success(num1 * num2)
    elif operation == "Division":
        if num2 != 0:
            st.success(num1 / num2)
        else:
            st.error("Division by zero is not allowed")
    elif operation == "Power":
        st.success(num1 ** num2)
    elif operation == "Square Root":
        if num1 >= 0:
            st.success(math.sqrt(num1))
        else:
            st.error("Square root of negative number is not allowed")
    elif operation == "Sine":
        st.success(math.sin(math.radians(num1)))
    elif operation == "Cosine":
        st.success(math.cos(math.radians(num1)))
    elif operation == "Tangent":
        st.success(math.tan(math.radians(num1)))
    elif operation == "Log":
        if num1 > 0:
            st.success(math.log10(num1))
        else:
            st.error("Log is only defined for positive numbers")