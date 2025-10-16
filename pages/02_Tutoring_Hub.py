# pages/02_Tutoring_Hub.py - ENHANCED VERSION

import streamlit as st
from config.student_profile import STUDENT_PROFILE
from utils.data_loader import load_course_data
from utils.document_handler import process_uploaded_files
from ai.client import get_ai_model
from ai.prompts import create_tutor_prompt

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="AI Tutoring Hub",
    page_icon="🧑‍🏫",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- PAGE HEADER ---
with st.container(gap=None, border=False):
    col_title, _ = st.columns([3, 1], gap=None)
    with col_title:
        st.title("AI Tutoring Hub")
        st.markdown(
            "Specialized AI tutors for each of your current courses. Upload lecture notes, "
            "assignments, or readings to get targeted, in-depth help. Your tutors use the "
            "**Socratic method** to help you truly *understand* the material."
            )


with st.container(gap="small", border=False):
    st.markdown(" ")
    st.markdown(" ")
    st.markdown(" ")
    st.markdown(" ")


# --- DATA LOADING & INITIALIZATION ---
course_catalog_df = load_course_data()

if course_catalog_df is None:
    st.error("❌ Failed to load course data. Tutors are unavailable.")
    st.stop()

# Initialize session state for tutor chats if it doesn't exist
if "tutor_chats" not in st.session_state:
    st.session_state.tutor_chats = {}

# --- VERIFY CURRENT COURSES ---
current_courses = list(STUDENT_PROFILE["current_courses"].values())
if not current_courses:
    st.warning("⚠️ No current courses found in your profile. Add courses to get started!")
    st.stop()

# --- DYNAMIC TUTOR TABS ---
course_tabs = st.tabs(current_courses)

for tab_index, course_title in enumerate(current_courses):
    with course_tabs[tab_index]:
        with st.container(gap="medium", border=True):
            # --- COURSE HEADER ---
            with st.container(gap=None, border=False):
                st.header(f"{course_title}")
                
                # Find course details from catalog
                course_details = course_catalog_df[course_catalog_df["Long Course Title"] == course_title]
                
                if not course_details.empty and "Units" in course_details.columns:
                    units = course_details["Units"].iloc[0]
                    st.caption(f"**Units:** {units} | **Tutor:** Professor Gemini")


            # --- FILE UPLOADER (Main Content Area) ---
            uploaded_files = None
            with st.expander("**Upload Course Materials** (Lecture Notes, Readings, Assignments)", expanded=True):
                st.markdown("*Upload your course materials so Professor Gemini can reference them in responses.*")
                
                uploaded_files = st.file_uploader(
                    label="Select files",
                    type=['pdf', 'txt', 'md', 'py', 'csv', 'png', 'jpg'],
                    accept_multiple_files=True,
                    key=f"uploader_{course_title}",
                    help="Supported: PDF, TXT, Markdown, Python, CSV, PNG, JPG"
                )
                
                if uploaded_files:
                    cols = st.columns(len(uploaded_files))
                    for idx, file in enumerate(uploaded_files):
                        with cols[idx]:
                            st.success(f"✓ {file.name}")
                            st.caption(f"{file.size:,} bytes")


            # --- INITIALIZE CHAT FOR THIS COURSE ---
            if course_title not in st.session_state.tutor_chats:
                model = get_ai_model()
                system_prompt = create_tutor_prompt(course_title, course_details)
                
                # Start chat with system prompt and opening greeting
                chat = model.start_chat(
                    history=[
                        {'role': 'user', 'parts': [system_prompt]},
                        {
                            'role': 'model',
                            'parts': [
                                f"Hello Laleh! I'm Professor Gemini, your tutor for {course_title}. Welcome! 📚\n\n"
                                "Here's how we work together:\n"
                                "- **Upload materials** (lecture notes, readings, assignments) so I can help based on *your* course content\n"
                                "- **Ask questions** about concepts you're struggling with\n"
                                "- **I'll guide you** through the material using questions and explanations—my goal is for you to *really* understand it\n"
                                "- **I'm honest**: if something's outside my scope (like what's on the exam), I'll tell you and point you to the right resource\n\n"
                                "What would you like to work on today? 💡"
                            ]
                        }
                    ]
                )
                
                st.session_state.tutor_chats[course_title] = {
                    "chat_instance": chat,
                    "messages": [],
                    "last_files": None
                }

            # --- CHAT DISPLAY AREA (Messages Scroll, Input Fixed at Bottom) ---
            # Display existing messages for this specific tutor chat
            for message in st.session_state.tutor_chats[course_title]["messages"]:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])

            # --- CHAT INPUT (Always at Bottom) ---
            user_input = st.chat_input(
                f"Ask Professor Gemini about {course_title}...",
                key=f"chat_input_{course_title}"
            )

            if user_input:
                # Add user message to chat history and display
                st.session_state.tutor_chats[course_title]["messages"].append({
                    "role": "user",
                    "content": user_input
                })
                
                with st.chat_message("user"):
                    st.markdown(user_input)

                # --- PROCESS FILES & SEND TO TUTOR ---
                with st.spinner("📚 Professor Gemini is thinking..."):
                    try:
                        # Process uploaded files into message parts
                        file_parts = process_uploaded_files(uploaded_files) if uploaded_files else []
                        
                        # Build message payload: user query + file contents
                        message_payload = [user_input] + file_parts
                        
                        # Send to the tutor's chat instance
                        chat_instance = st.session_state.tutor_chats[course_title]["chat_instance"]
                        response = chat_instance.send_message(message_payload)
                        
                        # Extract response text
                        ai_response_text = response.text
                        
                        # Add AI response to chat history
                        st.session_state.tutor_chats[course_title]["messages"].append({
                            "role": "assistant",
                            "content": ai_response_text
                        })
                        
                        # Display AI response
                        with st.chat_message("assistant"):
                            st.markdown(ai_response_text)
                    
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
                        st.info("💡 Try: uploading a different file format, or asking a simpler question.")

            # --- HELPFUL FOOTER FOR EACH COURSE ---
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.caption("💡 **Tip:** Upload your lecture notes for the best help")
            with col2:
                st.caption("📝 **Practice:** Ask the tutor to help you understand concepts")
            with col3:
                st.caption("❌ **Not allowed:** Having the tutor write assignments")