import streamlit as st
from moderation import moderate_message

st.set_page_config(page_title="Chat Moderation System", layout="centered")

st.title("🚨 AI Chat Abusive Language Filter")
st.markdown("### Real-time Content Moderation System")

user_input = st.text_area("Enter your message:", height=100)

if st.button("Analyze Message"):
    if user_input.strip() == "":
        st.warning("Please enter a message.")
    else:
        status, confidence = moderate_message(user_input)

        if status == "blocked":
            st.error("🚫 Message Blocked")
        else:
            st.success("✅ Message Allowed")

        st.info(f"Confidence Score: {confidence:.2f}")
