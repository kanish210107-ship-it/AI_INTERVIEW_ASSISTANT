import streamlit as st
from groq import Groq
st.set_page_config (page_title = "ai_interview_assist")
st.title("AI_INTERVIEW_ASSISTANT")
st.caption("created by kanishka")
roles=st.selectbox("job role",
["python developer","java developer","Data Analyst","Full Stack Developer"])
key = st.secrets["groqa_api_key"]
client = Groq(api_key=key)
prompt = "generate 5 interview questions for the role of" +role
if st.button("Generate response"):
  response = client.chat.completions.create(
    model = "openai/gpt-oss-120b",
    messages =[{"role":"system","content":"you are a 10 years experienced technical interviewer"},
               {"role":"user","content":prompt}],temperature = 0.7)
  output = response.choices[0].message.content
  st.write(output)
