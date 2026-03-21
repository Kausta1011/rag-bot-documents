def chunk_text(text, chunk_size = 1500, overlap = 500):
    chunks = []
    step = chunk_size - overlap

    for i in range(0, len(text), step):
        chunk = text[i:i+chunk_size]

        if chunk:
            chunks.append(chunk)

    return chunks




def load_pdf(file_bytes):
    import pymupdf
    doc = pymupdf.open(stream=file_bytes, filetype="pdf")
    
    full_text = ""
    for page in doc:
        full_text += page.get_text()
    
    return full_text


def process_document(file_bytes):
    text = load_pdf(file_bytes)
    chunks = chunk_text(text)
    return chunks





def store_in_db(chunks):
    import chromadb
    
    chroma_client = chromadb.Client()
    collection = chroma_client.get_or_create_collection(name="full_rag_AIML")
    
    for i, chunk in enumerate(chunks):
        collection.upsert(
            documents=[chunk],
            ids=[str(i)]
        )
    
    return collection


def retrieve_chunks(query, collection):
    results = collection.query(
        query_texts=[query],
        n_results=2
    )
    return results["documents"][0]




from groq import Groq
import os

groq_client = Groq(api_key = os.getenv("GROQ_API_KEY"))

def generate_answer(query, chunks):

    context = "\n\n".join(chunks)

    prompt = f"""
    Answer only from the context below. If answer is not present , say "I don't know".

    Context:
    {context}

    Question:
    {query}

    """

    response = groq_client.chat.completions.create(
        model = "llama-3.1-8b-instant",
        messages = [{"role":"user", "content":prompt}]
    )

    return response.choices[0].message.content



