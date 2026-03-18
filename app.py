import streamlit as st
from full_rag_pipeline import retrieve_chunks, generate_answer
st.title("RAG Document Q&A 🤖")

uploaded_file = st.file_uploader("Upload your PDF", type="pdf")

from full_rag_pipeline import process_document, store_in_db

if uploaded_file is not None:
    if st.button("Process Document"):
        with st.spinner("Processing document..."):
            chunks = process_document(uploaded_file)
            collection = store_in_db(chunks)

            st.session_state.collection = collection

        st.success("Document processed successfully!")

query = st.text_input("Ask a question")

if query:
    if "collection" in st.session_state:
        with st.spinner("Thinking..."):
            chunks = retrieve_chunks(query, st.session_state.collection)
            answer = generate_answer(query, chunks)

        st.markdown(f"**Answer:** {answer}")
    else:
        st.warning("Please upload and process a document first")