# -*- coding: utf-8 -*-
"""
Streamlit-based Universal File-to-Text Converter.

This script creates a simple web application using Streamlit that allows users to
upload various file formats (e.g., Word, Excel, PowerPoint) and converts them
into plain text or markdown format for preview and download.
"""

import streamlit as st
import os
import io
from markitdown import MarkItDown

# --- 1. Set up the Streamlit app UI ---
st.set_page_config(
    page_title="Universal File-to-Text Converter",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.title("Universal File-to-Text Converter")
st.markdown("### Drag, drop, and convert your documents to text.")

# --- 2. File Upload Widget ---
# This widget provides a drag-and-drop interface
uploaded_file = st.file_uploader(
    "Upload your file here",
    type=None,  # Accept any file type
    accept_multiple_files=False,
)

# --- 3. File Processing and Conversion Logic ---
if uploaded_file is not None:
    # Use the MarkItDown library for conversion
    md = MarkItDown()
    
    try:
        # We wrap the uploaded file in an in-memory buffer to pass to markitdown
        with io.BytesIO(uploaded_file.getvalue()) as buffer:
            # The core conversion logic
            result = md.convert(buffer)
        
        # Check if the conversion was successful
        if result and result.text_content:
            full_text = result.text_content
            
            # --- 4. Display the Text Preview ---
            # Display a preview of the first 1000 characters
            st.markdown("---")
            st.subheader("Converted Text Preview (First 1000 Characters)")
            st.text_area(
                "Preview", 
                full_text[:1000], 
                height=250, 
                disabled=True
            )
            
            # --- 5. Offer Download Option ---
            # Create a suitable filename for the output
            file_name, file_extension = os.path.splitext(uploaded_file.name)
            output_file_name = f"{file_name}_converted.txt"

            st.download_button(
                label="Download Full Text",
                data=full_text,
                file_name=output_file_name,
                mime="text/plain"
            )
            
            st.success("Conversion successful! Preview is available and you can download the full text.")
        else:
            st.error("Conversion returned no text content.")

    except Exception as e:
        # Handle any errors during conversion
        st.error(f"An error occurred during conversion: {e}")

# Add a simple footer for user guidance
st.markdown("---")
st.info("The converter works best with Microsoft Office documents (.docx, .xlsx, .pptx) and other text-based formats.")
