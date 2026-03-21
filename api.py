import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from full_rag_pipeline import process_document, store_in_db, retrieve_chunks, generate_answer

class QueryRequest(BaseModel):
    query: str

app = FastAPI()

collection = None

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    global collection

    logger.info("Upload request received")

    if not file.filename.lower().endswith(".pdf"):
        logger.warning("Invalid file type uploaded")
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")

    try:
        logger.info("Reading file")
        file_bytes = await file.read()

        logger.info("Processing document...")
        chunks = process_document(file_bytes)

        logger.info("Storing in database...")
        collection = store_in_db(chunks)

        logger.info("Document processed successfully")

    except Exception as e:
        logger.error(f"Error during upload: {str(e)}")
        raise HTTPException(status_code=500, detail="Document processing failed")

    return {"message": "Document processed successfully"}


@app.post("/query")
def query_rag(request: QueryRequest):
    global collection

    logger.info(f"Query received: {request.query}")

    if collection is None:
        logger.warning("Query attempted without uploading document")
        raise HTTPException(status_code=400, detail="No document uploaded yet")

    if not request.query.strip():
        logger.warning("Empty query received")
        raise HTTPException(status_code=400, detail="Query cannot be empty")

    try:
        logger.info("Retrieving relevant chunks...")
        chunks = retrieve_chunks(request.query, collection)

        logger.info("Generating answer from LLM...")
        answer = generate_answer(request.query, chunks)

        logger.info("Answer generated successfully")

    except Exception as e:
        logger.error(f"Error during query: {str(e)}")
        raise HTTPException(status_code=500, detail="Query failed")

    return {"answer": answer}