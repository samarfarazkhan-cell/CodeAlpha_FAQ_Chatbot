import streamlit as st

st.title("🤖 FAQ Chatbot")
st.write("Ask a question and get an instant answer.")

faq = {
    "what is your name": "I am a FAQ Chatbot.",
    "how are you": "I am fine, thank you!",
    "what is python": "Python is a popular programming language.",
    "what is ai": "AI stands for Artificial Intelligence.",
    "who created python": "Python was created by Guido van Rossum.",
    "what is machine learning": "Machine Learning is a branch of AI.",
    "what is streamlit": "Streamlit is a Python framework used to build web app",
    "what is the capital of india": "New Delhi is the capital of India.",
}

question = st.text_input("Ask a Question")

if st.button("Get Answer"):
    q = question.lower().strip().replace("?", "")

    if q in faq:
        st.success(faq[q])
    else:
        st.warning("Sorry, I don't know the answer to that question.")