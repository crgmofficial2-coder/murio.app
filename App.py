from pathlib import Path

import streamlit as st


st.set_page_config(page_title="My Profile", page_icon="👋", layout="centered")

profile_image = Path(__file__).parent / "Profile.jpg"

st.title("Hi, I'm Your Name! 👋")
st.subheader("Welcome to my personal profile")

left_column, right_column = st.columns([1, 2])

with left_column:
    st.image(profile_image, caption="My profile photo", width=220)

with right_column:
    st.header("About Me")
    st.write(
        "I'm a curious and creative person who enjoys learning new things "
        "and building useful projects. This is a little space to share who I am."
    )

st.header("Skills")
st.write("Here are a few things I enjoy working with:")
st.markdown("- Python\n- Streamlit\n- Problem solving")

st.header("Contact")
st.write("I'd love to hear from you!")
st.write("Email: [your.email@example.com](mailto:your.email@example.com)")