# utils/document_handler.py

import streamlit as st
# Note: We don't even need the 'google.generativeai' import here anymore.

def process_uploaded_files(uploaded_files):
    """
    Converts Streamlit UploadedFile objects into a list of dictionaries
    formatted for the Google Generative AI API's send_message method.
    """
    if not uploaded_files:
        return []
    
    parts = []
    for uploaded_file in uploaded_files:
        # Read the file content
        file_bytes = uploaded_file.getvalue()
        
        # Check if file is not empty
        if not file_bytes:
            continue

        # THE FIX: Instead of calling genai.Part, we create a dictionary
        # with the exact keys the API expects for a file part. The
        # .send_message() method knows how to handle this structure.
        parts.append({
            "mime_type": uploaded_file.type,
            "data": file_bytes,
        })
        
    return parts