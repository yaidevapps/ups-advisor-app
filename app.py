# app.py

import streamlit as st
from config.student_profile import STUDENT_PROFILE
from utils.data_loader import load_course_data
from logic.requirements_checker import (
    get_student_courses_df, # Import the helper function
    calculate_total_progress, 
    calculate_comm_major_progress, 
    calculate_biz_minor_progress
)
from ui.metrics import display_progress_metrics

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="UPS Advisor", page_icon="🎓", layout="wide")

# --- DATA & LOGIC ---
student_name = STUDENT_PROFILE.get("name", "Student")
course_catalog_df = load_course_data()

if course_catalog_df is not None:
    total_progress = calculate_total_progress(course_catalog_df)
    comm_progress = calculate_comm_major_progress(course_catalog_df)
    biz_progress = calculate_biz_minor_progress(course_catalog_df)
else:
    st.error("Failed to load course data. Cannot calculate progress.")
    st.stop()


# --- MAIN PAGE CONTENT ---
with st.container(gap=None, border=False):
    st.title(f"UPS Advisor Dashboard for {student_name}")
    st.markdown(f"Major: {STUDENT_PROFILE['major']} | Minor: {STUDENT_PROFILE['minor']}")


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


st.markdown("---")


# --- DEBUGGING PANEL ---
with st.expander("Show/Hide Data Matching Debugger"):
    st.subheader("Course Matching Diagnostic")
    
    # Get the dataframes for completed and current courses
    completed_df = get_student_courses_df(course_catalog_df, "completed")
    current_df = get_student_courses_df(course_catalog_df, "current")
    
    st.write(f"**Found {len(completed_df)} matching 'Completed' courses in the catalog.**")
    if not completed_df.empty:
        st.dataframe(completed_df)

    st.write(f"**Found {len(current_df)} matching 'Current' courses in the catalog.**")
    if not current_df.empty:
        st.dataframe(current_df)

    if len(completed_df) == 0 and len(current_df) == 0:
        st.error("Warning: No courses from the student profile could be matched in the course catalog. This is why all progress is zero. Please verify the course titles in `config/student_profile.py` are present in your CSV.")