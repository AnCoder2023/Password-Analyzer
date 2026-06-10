import streamlit as st
import re

# Password Analysis Function
def analyze_password(password):

    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letters")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letters")

    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Add numbers")

    if re.search(r"[!@#$%^&*]", password):
        score += 1
    else:
        suggestions.append("Add special characters")

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, suggestions


# Streamlit UI
st.set_page_config(page_title="Password Analyzer")

st.title("🔐 Password Analyzer")

st.write(
    "Analyze password strength and get recommendations to improve security."
)

password = st.text_input(
    "Enter Password",
    type="password"
)

if password:

    strength, suggestions = analyze_password(password)

    # Progress Bar
    if strength == "Weak":
        st.progress(25)
    elif strength == "Medium":
        st.progress(60)
    else:
        st.progress(100)

    st.subheader(f"Strength: {strength}")

    if strength == "Strong":
        st.success("Strong Password")

    elif strength == "Medium":
        st.warning("Medium Password")

    else:
        st.error("Weak Password")

    if suggestions:

        st.subheader("Recommendations")

        for item in suggestions:
            st.write("-", item)

    else:
        st.success("Excellent Password! No improvements needed.")