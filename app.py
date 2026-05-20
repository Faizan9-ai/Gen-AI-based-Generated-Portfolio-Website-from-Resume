import streamlit as st
import streamlit.components.v1 as components

from utils.extractor import extract_resume_text
from utils.code_generator import (
    generate_structured_website_prompt,
    generate_website_code,
    split_generated_code
)
from utils.zip_exporter import save_website_files, create_zip_file


st.set_page_config(
    page_title="AI Portfolio Website Generator",
    page_icon="🌐",
    layout="wide"
)

st.title("AI-Generated Portfolio Website from Resume")

st.write(
    "Upload your resume in PDF or DOCX format. "
    "The app will generate a complete portfolio website using AI."
)

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)

if uploaded_file is not None:
    st.success("Resume uploaded successfully.")

    if st.button("Generate Portfolio Website"):
        try:
            with st.spinner("Extracting resume text..."):
                resume_text = extract_resume_text(uploaded_file)

            if not resume_text:
                st.error("Could not extract text from the resume.")
                st.stop()

            st.subheader("Extracted Resume Text")
            with st.expander("View Resume Text"):
                st.text(resume_text)

            with st.spinner("Generating structured website specification..."):
                structured_data = generate_structured_website_prompt(resume_text)

            st.subheader("Structured Website Specification")
            with st.expander("View Website Specification"):
                st.text(structured_data)

            with st.spinner("Generating HTML, CSS, and JavaScript code..."):
                generated_code = generate_website_code(structured_data)

            html_code, css_code, js_code = split_generated_code(generated_code)

            full_preview_code = f"""
            <html>
            <head>
                <style>
                {css_code}
                </style>
            </head>
            <body>
                {html_code}
                <script>
                {js_code}
                </script>
            </body>
            </html>
            """

            save_website_files(html_code, css_code, js_code)
            zip_path = create_zip_file()

            st.success("Portfolio website generated successfully.")

            st.subheader("Website Preview")
            components.html(full_preview_code, height=800, scrolling=True)

            st.subheader("Generated Code")

            tab1, tab2, tab3 = st.tabs(["index.html", "style.css", "script.js"])

            with tab1:
                st.code(html_code, language="html")

            with tab2:
                st.code(css_code, language="css")

            with tab3:
                st.code(js_code, language="javascript")

            with open(zip_path, "rb") as file:
                st.download_button(
                    label="Download Portfolio ZIP",
                    data=file,
                    file_name="portfolio_website.zip",
                    mime="application/zip"
                )

        except Exception as e:
            st.error(f"Error: {e}")