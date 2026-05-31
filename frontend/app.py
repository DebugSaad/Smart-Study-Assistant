import requests
import streamlit as st

st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚",
    layout="centered",
    initial_sidebar_state="expanded"
)

st.title("AI Study & Privacy Assistant")
st.caption("A smart RAG-powered companion with agentic tools and session memory.")

BACKEND_URL = "http://localhost:8000"

with st.sidebar:
    st.header("📄 Knowledge Base Ingestion")
    st.write("Upload reference documents to populate your vector database storage.")
    
    uploaded_file = st.file_uploader(
        "Choose a study guide or policy document", 
        type=["pdf", "txt"],
        help="Supported formats: .pdf, .txt"
    )
    
    if st.button("Upload & Process", use_container_width=True):
        if uploaded_file:
           
            with st.spinner("Processing document chunks & compiling FAISS maps..."):
                try:

                    files = {
                        "file": (
                            uploaded_file.name, 
                            uploaded_file.getvalue(), 
                            uploaded_file.type
                        )
                    }
                    
                    response = requests.post(f"{BACKEND_URL}/upload", files=files)
                    if response.status_code == 200:
                        st.success(f"Successfully processed '{uploaded_file.name}'!")
                    else:
                        error_detail = response.json().get("detail", "Unknown server error.")
                        st.error(f"Ingestion failed: {error_detail}")
                        
                except requests.exceptions.ConnectionError:
                    st.error("Connection Refused! Make sure your FastAPI backend server is running on port 8000.")
        else:
            st.warning("Please select a file from your computer first.")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "session_id" not in st.session_state:
    st.session_state.session_id = "default_student_session"


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask anything about your document or research topic..."):
    
    with st.chat_message("user"):
        st.markdown(prompt)

    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        with st.spinner("Analyzing document context & consulting tools..."):
            try:
               
                payload = {
                    "question": prompt,
                    "session_id": st.session_state.session_id
                }
                
                response = requests.post(f"{BACKEND_URL}/chat", json=payload)
                
                if response.status_code == 200:

                    ai_response = response.json().get("response", "No response text found.")

                    st.markdown(ai_response)
                    st.session_state.messages.append({"role": "assistant", "content": ai_response})
                else:
                    error_detail = response.json().get("detail", "Unknown server calculation error.")
                    st.error(f"Error from backend: {error_detail}")
                    
            except requests.exceptions.ConnectionError:
                st.error("Connection Refused! Ensure your FastAPI server is running on port 8000.")