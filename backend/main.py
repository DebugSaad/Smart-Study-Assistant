import os
import shutil
from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from rag import ingest_document
from agent import get_response
from fastapi import HTTPException

app = FastAPI(
    title="Personal Data Privacy & Study Assistant Backend",
    description="FastAPI endpoints for multi-document RAG ingestion and conversational tool-calling agents.",
    version="1.0.0"
)

class ChatRequest(BaseModel):
    question: str
    session_id: str

    model_config = {
        "json_schema_extra": {
            "example": {
                "question": "What does section 4 say about third-party data tracking?",
                "session_id": "student_session_99"
            }
        }
    }

os.makedirs("uploads", exist_ok=True)

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    try:
        file_path = f"uploads/{file.filename}"
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        ingestion_status = ingest_document(file_path)
        
        return {
            "status": "success",
            "filename": file.filename,
            "saved_at": file_path,
            "details": ingestion_status
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"File uploading failed: {str(e)}")


@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        ai_output = get_response(request.question, request.session_id)
        return {
            "status": "success",
            "session_id": request.session_id,
            "response": ai_output
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Agent executor loop failed: {str(e)}")