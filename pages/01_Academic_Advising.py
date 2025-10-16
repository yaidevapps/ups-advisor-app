# pages/01_Academic_Advising.py

import streamlit as st
from ai.client import get_ai_model
from ai.prompts import create_system_prompt
from utils.data_loader import load_course_data
from ui.metrics import display_progress_metrics
from logic.requirements_checker import (
    calculate_total_progress, 
    calculate_comm_major_progress, 
    calculate_biz_minor_progress
)
from ui.tables import display_recommended_courses

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="AI Academic Advisor", page_icon="🤖", layout="wide")

# --- INITIALIZATION & DATA LOADING ---
course_catalog_df = load_course_data()
if course_catalog_df is not None:
    # Perform logic calculations
    total_progress = calculate_total_progress(course_catalog_df)
    comm_progress = calculate_comm_major_progress(course_catalog_df)
    biz_progress = calculate_biz_minor_progress(course_catalog_df)
    
    # Initialize AI model and prompt
    system_prompt = create_system_prompt(course_catalog_df)
    model = get_ai_model()
    chat = model.start_chat(
        history=[
            {'role': 'user', 'parts': [system_prompt]},
            {'role': 'model', 'parts': ["Hello Laleh! I've reviewed your record. How can I help you plan your courses today?"]}
        ]
    )
else:
    st.error("Could not load course data. The AI advisor is unavailable.")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []
    

# --- PAGE CONTENT ---
with st.container(gap=None, border=False):
    st.title("AI Academic Advisor")
    st.markdown("Your current academic progress is summarized below. Ask me anything about your next steps!")


with st.container(gap="small", border=False):
    st.markdown(" ")
    st.markdown(" ")
    st.markdown(" ")
    st.markdown(" ")


# --- DISPLAY PROGRESS METRICS ---
display_progress_metrics(total_progress, comm_progress, biz_progress)


with st.container(gap="small", border=False):
    st.markdown(" ")
    st.markdown(" ")
    st.markdown(" ")
    st.markdown(" ")


# --- CHAT INTERFACE ---
with st.container(gap="medium", border=True):
    st.header("Start a Conversation")
    
    # Create a container for messages that will scroll
    chat_messages_container = st.container()
    
    # Capture user input FIRST (before displaying messages)
    prompt = st.chat_input("What should I take next semester?")
    
    # NOW display messages in the dedicated container
    with chat_messages_container:
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
    
    # Process new message if one was submitted
    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with chat_messages_container.chat_message("user"):
            st.markdown(prompt)

        with st.spinner("Thinking..."):
            response = chat.send_message(prompt)
        
        ai_response_text = response.text
        
        st.session_state.messages.append({"role": "assistant", "content": ai_response_text})
        with chat_messages_container.chat_message("assistant"):
            st.markdown(ai_response_text)
        
        display_recommended_courses(ai_response_text, course_catalog_df)