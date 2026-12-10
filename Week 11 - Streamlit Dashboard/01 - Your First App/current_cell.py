import streamlit as st

st.title("Ops Console")
name = st.text_input("Your name")

if "click_count" not in st.session_state:
    st.session_state.click_count = 0

if st.button("Count click"):
    st.session_state.click_count += 1

st.write("Input value:", name)
st.write("Button clicks:", st.session_state.click_count)
