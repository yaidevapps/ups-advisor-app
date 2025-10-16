# logic/requirements_checker.py

from config.student_profile import STUDENT_PROFILE
import pandas as pd

def get_student_courses_df(course_catalog_df, course_type="completed"):
    """
    Helper function to get a DataFrame of the student's courses.
    This version is robust against whitespace and case-sensitivity issues.
    """
    if course_type == "completed":
        profile_titles = list(STUDENT_PROFILE["completed_courses"].values())
    elif course_type == "current":
        profile_titles = list(STUDENT_PROFILE["current_courses"].values())
    else:
        return pd.DataFrame()

    cleaned_profile_titles = [title.strip().lower() for title in profile_titles]
    cleaned_catalog_titles = course_catalog_df["Long Course Title"].str.strip().str.lower()
    student_df = course_catalog_df[cleaned_catalog_titles.isin(cleaned_profile_titles)].copy()
    
    return student_df

def calculate_total_progress(course_catalog_df):
    """Calculates total completed units using the reliable 'Units' column."""
    completed_courses_df = get_student_courses_df(course_catalog_df, "completed")
    total_units = completed_courses_df["Units"].sum() # <-- USE CORRECT COLUMN
    return {"completed": total_units, "required": 32}

def calculate_comm_major_progress(course_catalog_df):
    """Calculates major progress using the reliable 'Units' column."""
    all_student_courses_df = pd.concat([
        get_student_courses_df(course_catalog_df, "completed"),
        get_student_courses_df(course_catalog_df, "current")
    ])
    
    comm_courses_df = all_student_courses_df[
        all_student_courses_df['Long Course Title'].str.contains("Communication|Yoga|Buddhism", na=False, case=False)
    ].copy()
    
    units_completed = comm_courses_df["Units"].sum() # <-- USE CORRECT COLUMN
    
    return {"units_completed": units_completed, "units_required": 9}

def calculate_biz_minor_progress(course_catalog_df):
    """Calculates minor progress using the reliable 'Units' column."""
    all_student_courses_df = pd.concat([
        get_student_courses_df(course_catalog_df, "completed"),
        get_student_courses_df(course_catalog_df, "current")
    ])
    
    econ_df = all_student_courses_df[all_student_courses_df["Long Course Title"].str.contains("Markets and Macroeconomics", na=False, case=False)]
    stats_df = all_student_courses_df[all_student_courses_df["Long Course Title"].str.contains("Applied Statistics", na=False, case=False)]
    bus_electives_df = all_student_courses_df[all_student_courses_df['Long Course Title'].str.contains("Business Foundations", na=False, case=False)]
    
    # Sum the units from the reliable 'Units' column for each part of the minor
    units_completed = econ_df["Units"].sum() + stats_df["Units"].sum() + bus_electives_df["Units"].sum() # <-- USE CORRECT COLUMN

    return {"units_completed": units_completed, "units_required": 6}