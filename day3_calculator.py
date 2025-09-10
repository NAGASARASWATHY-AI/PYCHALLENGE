import streamlit as st

# App title
st.title("🧮 Simple Calculator")

# Input numbers
num1 = st.number_input("Enter first number:", step=1.0, format="%.2f")
num2 = st.number_input("Enter second number:", step=1.0, format="%.2f")

# Operation selection
operation = st.radio(
    "Choose Operation:",
    ["➕ Addition", "➖ Subtraction", "✖ Multiplication", "➗ Division"],
    horizontal=True
)

# Calculate button
if st.button("🔢 Calculate"):
    result = None

    if operation.startswith("➕"):
        result = num1 + num2
    elif operation.startswith("➖"):
        result = num1 - num2
    elif operation.startswith("✖"):
        result = num1 * num2
    elif operation.startswith("➗"):
        if num2 == 0:
            st.error("🚨 Cannot divide by zero!")
        else:
            result = num1 / num2

    if result is not None:
        st.success(f"✅ Result: **{result:.2f}**")
