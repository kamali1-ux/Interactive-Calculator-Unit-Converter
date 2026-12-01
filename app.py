
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Interactive Calculator",
    page_icon="🧮",
    layout="centered"
)

# App heading
st.title("🧮 Interactive Calculator")
st.subheader("Calculator & Unit Converter")
st.write("Perform calculations and convert units easily.")

st.divider()

# Select operation
operation = st.selectbox(
    "Choose an operation",
    [
        "Addition",
        "Subtraction",
        "Multiplication",
        "Division",
        "KM to Miles",
        "Celsius to Fahrenheit",
        "KG to Pounds"
    ]
)

# Arithmetic operations
if operation in ["Addition", "Subtraction",
                 "Multiplication", "Division"]:

    st.subheader("Arithmetic Calculator")

    num1 = st.number_input("Enter first number", value=0.0)
    num2 = st.number_input("Enter second number", value=0.0)

    if st.button("Calculate"):
        if operation == "Addition":
            result = num1 + num2

        elif operation == "Subtraction":
            result = num1 - num2

        elif operation == "Multiplication":
            result = num1 * num2

        else:
            if num2 == 0:
                st.error("Cannot divide by zero!")
                result = None
            else:
                result = num1 / num2

        if result is not None:
            st.success(f"Result: {result}")

# Unit conversions
else:
    st.subheader("Unit Converter")

    if operation == "KM to Miles":
        value = st.number_input("Enter kilometres", value=0.0)

        if st.button("Convert"):
            result = value * 0.621371
            st.success(f"{value} KM = {result:.4f} Miles")

    elif operation == "Celsius to Fahrenheit":
        value = st.number_input("Enter Celsius", value=0.0)

        if st.button("Convert"):
            result = (value * 9 / 5) + 32
            st.success(f"{value} °C = {result:.2f} °F")

    elif operation == "KG to Pounds":
        value = st.number_input("Enter kilograms", value=0.0)

        if st.button("Convert"):
            result = value * 2.20462
            st.success(f"{value} KG = {result:.4f} Pounds")

st.divider()
st.caption("Developed by Kamali M | Python Programming Project 01")
