# PyStar Challenge 1 - Reset Name & Age
# Features:
# 1. Greeting with emoji based on age
# 2. Year when user turns 100
# 3. Theme color selection
# 4. Reset button clears Name, Age, and Theme to defaults

import streamlit as st
import datetime

st.title("👋 Welcome to PyStar Greeting Form")

# --- Initialize defaults only once ---
if "name" not in st.session_state:
    st.session_state.name = ""
if "age" not in st.session_state:
    st.session_state.age = 20
if "theme" not in st.session_state:
    st.session_state.theme = "blue"

# --- Widgets linked to session_state ---
name = st.text_input("Enter your Name:", key="name")
age = st.slider("Select your Age:", min_value=1, max_value=100, key="age")
theme_color = st.selectbox("Choose a Theme Color:",
                           ["blue", "green", "orange", "red", "purple"],
                           key="theme")

# --- Greeting button ---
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

# --- Reset button ---
if st.button("Reset"):
    # Reset widgets back to defaults
    st.session_state.name = ""
    st.session_state.age = 20
    st.session_state.theme = "blue"
    st.rerun()   # refresh app so defaults show in UI
