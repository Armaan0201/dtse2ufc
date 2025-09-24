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
import math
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

            # --- 4. Create and Manage Tabs ---
            tab1, tab2 = st.tabs(["Converter", "File Size Comparison"])

            with tab1:
                # Display the Text Preview
                st.subheader("Converted Text Preview (First 1000 Characters)")
                st.text_area(
                    "Preview", 
                    full_text[:1000], 
                    height=250, 
                    disabled=True
                )
                
                # Offer Download Option
                file_name, file_extension = os.path.splitext(uploaded_file.name)
                output_file_name = f"{file_name}_converted.txt"

                st.download_button(
                    label="Download Full Text",
                    data=full_text,
                    file_name=output_file_name,
                    mime="text/plain"
                )
                
                st.success("Conversion successful! Preview is available and you can download the full text.")

            with tab2:
                st.subheader("File Size Comparison")
                
                # Get the size of the original uploaded file in bytes
                original_size_bytes = uploaded_file.size
                
                # Get the size of the converted text in bytes
                converted_size_bytes = len(full_text.encode('utf-8'))
                
                # Function to convert bytes to human-readable format
                def convert_bytes_to_human_readable(size_bytes):
                    if size_bytes == 0:
                        return "0 B"
                    size_name = ("B", "KB", "MB", "GB", "TB", "PB", "EB", "ZB", "YB")
                    i = int(math.floor(math.log(size_bytes, 1024)))
                    p = math.pow(1024, i)
                    s = round(size_bytes / p, 2)
                    return "%s %s" % (s, size_name[i])

                # Calculate the percentage reduction
                if original_size_bytes > 0:
                    reduction_percent = ((original_size_bytes - converted_size_bytes) / original_size_bytes) * 100
                else:
                    reduction_percent = 0

                # Create a table to display the results
                comparison_data = {
                    "Metric": ["Original File Size", "Converted .txt File Size"],
                    "Size": [
                        convert_bytes_to_human_readable(original_size_bytes),
                        convert_bytes_to_human_readable(converted_size_bytes)
                    ]
                }
                st.table(comparison_data)

                # Show the percentage reduction
                st.markdown(f"**Text version is {reduction_percent:.2f}% smaller.**")
                
        else:
            st.error("Conversion returned no text content.")

    except Exception as e:
        # Handle any errors during conversion
        st.error(f"An error occurred during conversion: {e}")

# Add a simple footer for user guidance
st.markdown("---")
st.info("The converter works best with Microsoft Office documents (.docx, .xlsx, .pptx) and other text-based formats.")
