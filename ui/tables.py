# ui/tables.py

import streamlit as st
import pandas as pd

def display_recommended_courses(ai_response, course_catalog_df):
    """
    Parses the AI response for course titles and displays a filtered table.
    """
    st.subheader("Recommended Courses")
    
    recommended_titles = []
    for title in course_catalog_df["Long Course Title"]:
        if title in ai_response:
            recommended_titles.append(title)
            
    if not recommended_titles:
        st.info("No specific courses from the catalog were mentioned in the AI's last response.")
        return

    filtered_df = course_catalog_df[course_catalog_df["Long Course Title"].isin(recommended_titles)]
    
    # --- THIS IS THE CORRECTED PART ---
    # We are now passing the entire 'filtered_df' to the function,
    # which will include all columns and automatically add a scrollbar if needed.
    st.dataframe(
        filtered_df, # <-- Pass the whole DataFrame
        hide_index=True,
        width="stretch"
    )