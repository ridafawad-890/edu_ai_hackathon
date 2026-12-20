
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="EduPath AI",
    page_icon="🎓",
    layout="wide"
)

# Application title
st.title("🎓 EduPath AI")

st.subheader("Your Personalized Learning Assistant")

st.write(
    "Discover courses, articles, and learning resources "
    "based on your interests."
)

# User input
topic = st.text_input(
    "What do you want to learn?",
    placeholder="Example: Python, Artificial Intelligence, Web Development"
)

level = st.selectbox(
    "Select your current level",
    ["Beginner", "Intermediate", "Advanced"]
)

# Button
if st.button("Find Learning Resources"):
    if topic.strip():
        st.success(f"Your learning journey for {topic} is starting!")
        st.write(f"Your selected level: {level}")
    else:
        st.warning("Please enter a learning topic.")
