
import streamlit as st
from groq import Groq
st.set_page_config(
    page_title="AI Interview Assistant",
    page_icon="🎯",
    layout="wide"
)
st.title("🎯 AI INTERVIEW ASSISTANT")
st.caption("Created by Kanishka")

st.divider()
key = st.secrets["groqa_api_key"]
client = Groq(api_key=key)
st.sidebar.title("👩‍💻 My Dashboard")
with st.sidebar.expander("👤 Your Profile", expanded=True):

    st.write("**Name:** Kanishka")
    st.write("**Year:** Third Year")
    st.write("**College:** Sethu Institute of Technology")

    st.write("**Self Introduction:**")

    st.write("""
    I am an Artificial Intelligence and Data Science student.
    I am interested in software development, programming
    and emerging AI technologies.
    """)
with st.sidebar.expander("📌 Project Description"):

    st.write("**Project Name:** AI Interview Assistant")

    st.write("""
    AI Interview Assistant is an AI-powered application
    that generates technical interview questions based
    on the selected job role and difficulty level.

    It helps students prepare for technical interviews
    using different AI models.
    """)
st.subheader("Generate Interview Questions")
role = st.selectbox(
    "Select Job Role",
    [
        "Python Developer",
        "Java Developer",
        "Data Analyst",
        "Full Stack Developer"
    ]
)
difficulty = st.selectbox(
    "Select Difficulty Level",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)
model = st.radio(
    "Choose AI Model",
    [
        "openai/gpt-oss-120b",
        "openai/gpt-oss-20b",
        "qwen/qwen3-32b"
    ],
    horizontal=True
)

st.divider()
prompt = f"""
You are conducting a technical interview.

Generate exactly 5 interview questions
for the job role: {role}

Difficulty Level: {difficulty}

Provide clear and relevant technical interview questions.
Number the questions from 1 to 5.
"""
if st.button("🚀 Generate Interview Questions"):

    try:

      
        with st.spinner("Generating interview questions... Please wait"):

            response = client.chat.completions.create(

                model=model,

                messages=[
                    {
                        "role": "system",
                        "content": "You are a technical interviewer with 10 years of experience."
                    },

                    {
                        "role": "user",
                        "content": prompt
                    }
                ],

                temperature=0.7
            )

            output = response.choices[0].message.content
        st.success("Interview Questions Generated Successfully!")

        st.subheader("📝 Your Interview Questions")

        st.write(output)

    except Exception as e:

        st.error(f"Something went wrong: {e}")
st.divider()

st.caption("AI Interview Assistant | Developed by Kanishka")
