import os
import uuid
from datetime import datetime
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models import FileMetadata

# Create database tables when the app runs for the first time
Base.metadata.create_all(bind=engine)

# Initialize the FastAPI app
app = FastAPI()

# Allow frontend pages to access backend APIs (CORS settings)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow all origins for now
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Directory where uploaded files will be saved
UPLOAD_DIR = "static/uploaded_files"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Function to get a database session whenever we need to connect to the DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# --- API 1: Upload Document ---
@app.post("/upload-document")
async def upload_document(file: UploadFile = File(...)):
    try:
        # Create a unique name for every uploaded file using UUID
        file_ext = os.path.splitext(file.filename)[1]
        unique_name = f"{uuid.uuid4()}{file_ext}"
        file_path = os.path.join(UPLOAD_DIR, unique_name)

        # Save the uploaded file locally
        with open(file_path, "wb") as f:
            f.write(await file.read())

        # Get file size in bytes
        file_size = os.path.getsize(file_path)

        # Save file information in the database
        db = SessionLocal()
        metadata = FileMetadata(
            original_filename=file.filename,
            system_filename=unique_name,
            file_size_bytes=file_size,
            uploaded_at=datetime.utcnow()
        )
        db.add(metadata)
        db.commit()
        db.refresh(metadata)
        db.close()

        # Send a success message as response
        return JSONResponse(content={"message": "File uploaded successfully!"})

    except Exception as e:
        # If something goes wrong, show an error message
        raise HTTPException(status_code=500, detail=str(e))


# --- API 2: Get All Uploaded Files ---
@app.get("/files")
def get_files():
    # Fetch all file records from the database
    db = SessionLocal()
    files = db.query(FileMetadata).all()
    db.close()
    return files


# Mount the static folder (for CSS, JS, and uploaded files)
app.mount("/static", StaticFiles(directory="static"), name="static")


# --- Route to show the upload page ---
@app.get("/upload", response_class=HTMLResponse)
def get_upload_page():
    # Read and return the HTML file for the upload page
    with open("templates/upload.html", "r", encoding="utf-8") as f:
        html_content = f.read()
    return html_content


# --- Route to show the history page ---
@app.get("/history", response_class=HTMLResponse)
def get_history_page():
    # Read and return the HTML file for the history page
    with open("templates/history.html", "r", encoding="utf-8") as f:
        html_content = f.read()
    return html_content
