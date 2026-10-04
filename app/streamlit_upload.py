import streamlit as st
import requests

st.set_page_config(
    page_title="Personal Knowledge Assistant",
    page_icon="📚"
)

st.title("Personal Knowledge Assistant")

# Department dropdown
Department = st.selectbox(
    "Select Department",
    ["Finance", "HR", "IT"]
)

# PDF upload
uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    st.write("Selected file:", uploaded_file.name)
    st.write("Department:", Department)

    if st.button("Upload Document"):

        files = {
                    "file": (
                    uploaded_file.name,
                    uploaded_file.getvalue(),
                    "application/pdf"
                    )
                }

        data = {
            "Department": Department
        }

        response = requests.post(
            "http://localhost:8000/upload",
            files=files,
            data=data
        )

        if response.status_code == 200:
            st.success("Document uploaded successfully!")

        else:
            st.error(
                f"Upload failed: {response.text}"
            )