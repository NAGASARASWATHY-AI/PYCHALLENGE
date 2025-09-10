# PyStar Challenge 1 - Final Extended Version (Proper Reset)
# Features:
# 1. Greeting with emoji based on age
# 2. Year when user turns 100
# 3. Theme color selection
# 4. Reset button clears everything (name, age, theme, and message)

import streamlit as st
import datetime

st.title("👋 Welcome to PyStar Greeting Form")

# 1️⃣ Name input
name = st.text_input("Enter your Name:", key="name")

# 2️⃣ Age slider
age = st.slider("Select your Age:", min_value=1, max_value=100, value=20, key="age")

# 3️⃣ Theme color dropdown
theme_color = st.selectbox(
    "Choose a Theme Color:",
    ["blue", "green", "orange", "red", "purple"],
    key="theme"
)

# 4️⃣ Greeting button
if st.button("Say Hello"):
    if name:
        # 🎭 Emoji logic
        if age < 13:
            emoji = "🧒 (Child)"
        elif age < 60:
            emoji = "🧑 (Adult)"
        else:
            emoji = "👴 (Senior)"
        
        # 📅 Year when user turns 100
        current_year = datetime.datetime.now().year
        year_turns_100 = current_year + (100 - age)

        # 🎨 Styled message
        st.markdown(
            f"""
            <div style="background-color:{theme_color}; padding:15px; border-radius:10px; color:white;">
                <h3>Hello, {name}! 🎉</h3>
                <p>You are {age} years old {emoji}.</p>
                <p>You will turn 100 in the year <b>{year_turns_100}</b> 🗓️.</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.warning("⚠️ Please enter your name before greeting.")

# 5️⃣ Reset button
if st.button("Reset"):
    # Reset all widget values safely
    st.session_state.clear()   # clears all stored widget states
    st.rerun()                 # restart app so defaults apply
