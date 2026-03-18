import streamlit as st
from full_rag_pipeline import retrieve_chunks, generate_answer
st.title("RAG Document Q&A 🤖")

uploaded_file = st.file_uploader("Upload your PDF", type="pdf")

from full_rag_pipeline import process_document, store_in_db

if uploaded_file is not None:
    if "collection" not in st.session_state:
        if st.button("Process Document"):
            with st.spinner("Processing document..."):
                chunks = process_document(uploaded_file)
                collection = store_in_db(chunks)

                st.session_state.collection = collection

            st.success("Document processed successfully!")
    else:
        st.info("Document already processed ✅")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
query = st.chat_input("Ask a question")

if query:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    # Generate response
    if "collection" in st.session_state:
        with st.spinner("Thinking..."):
            chunks = retrieve_chunks(query, st.session_state.collection)
            answer = generate_answer(query, chunks)

        # Show assistant response
        with st.chat_message("assistant"):
            st.markdown(answer)

        st.session_state.messages.append({"role": "assistant", "content": answer})
    else:
        st.warning("Please upload and process a document first")