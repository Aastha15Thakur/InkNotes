import streamlit as st
import boto3
import json
def generate_text_with_nova(prompt):
    client=boto3.client(
        service_name="bedrock-runtime",
        region_name="us-east-1"
    )
    
    response = client.converse(
        modelId="amazon.nova-lite-v1:0",
        messages=[
            {
                "role":"user",
                "content":[
                    {
                        "text":prompt
                    }
                ]
            }
        ]
    )

    return response["output"]["message"]["content"][0]["text"]

def build_prompt(mode,tone,text):
    base_prompt = f"""
You are InkNotes, an AI writing assistant for students.

Rules:
- Use clear,studentfriendly language
- Avoid unnecessary complexity
- Use short paragraphs
- Answer according to the tone
- Be accurate and easy to understand
"""
    if mode =="Explain a topic":
        task=f"""
Task:
Write a {tone.lower()} explanation for students about topic below.
Topic:
{text}
"""
    elif mode =="Rewrite text":
        task = f"""
Task:
Rewrite the following text in a {tone.lower()} tone.
Make it clearer and more student-friendly.
Text:
{text}
"""
    else:
        task = f"""
Task:
Create short, exam-friendly notes in a {tone.lower()} tone from the following topic.
Topic:
{text}
"""
    return base_prompt + task
st.set_page_config(
    page_title=("InkNotes"),
    layout="centered"
)
st.markdown(
    """
    <style>
        .block-container {
            padding-top: 0rem !important;
        }
        header { 
            visibility: hidden; 
        }
        .stApp {
            margin-top: -5px;
        }
    </style>
    """,
    unsafe_allow_html=True
)
st.title("InkNotes")
st.caption("An AI-powered writing assistant for students, built with Amazon Nova.")
mode = st.selectbox(
    "What do you want to do?",
    ["Explain a topic","Rewrite text","Create a short note"]
)
tone=st.selectbox(
    "Choose tone",
    ["Simple","Formal","Poetic"]
)
user_input=st.text_input(
    "Enter your text or topic",
    placeholder="e.g. Climate change, French Revolution, Plastic pollution"
)


if st.button("Generate"):
    if user_input.strip()=="":
        st.warning("Please enter something")
    else:
        prompt = build_prompt(mode,tone,user_input)
        with st.spinner("InkNotes is writing..."):
            result=generate_text_with_nova(prompt)
            st.divider()
            st.markdown(result)
        