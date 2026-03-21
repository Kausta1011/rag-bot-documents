import streamlit as st
import requests

st.title("RAG Document Q&A 🤖")

# ---------------- UPLOAD ---------------- #

uploaded_file = st.file_uploader("Upload your PDF", type="pdf")

if uploaded_file is not None:
    if st.button("Process Document"):
        with st.spinner("Uploading and processing..."):
            files = {"file": uploaded_file}

            response = requests.post(
                "https://rag-bot-documents.onrender.com/upload",
                files=files
            )

            if response.status_code == 200:
                st.success("Document processed successfully!")
                st.session_state.processed = True
            else:
                st.error(response.json().get("detail", "Upload failed"))

# ---------------- CHAT ---------------- #

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

query = st.chat_input("Ask a question")

if query:
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    if "processed" in st.session_state:
        with st.spinner("Thinking..."):
            response = requests.post(
                "https://rag-bot-documents.onrender.com/query",
                json={"query": query}
            )

            if response.status_code == 200:
                answer = response.json()["answer"]
            else:
                answer = response.json().get("detail", "Something went wrong")

        with st.chat_message("assistant"):
            st.markdown(answer)

        st.session_state.messages.append({"role": "assistant", "content": answer})
    else:
        st.warning("Please upload and process a document first")