from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from database import Base

# This model represents the table where all uploaded file details will be stored
class FileMetadata(Base):
    __tablename__ = "files_metadata"  # Name of the table in the database

    # Unique ID for each file record
    id = Column(Integer, primary_key=True, index=True)

    # The original name of the file that user uploaded
    original_filename = Column(String, nullable=False)

    # The unique name that system generates and saves locally
    system_filename = Column(String, nullable=False)

    # File size in bytes
    file_size_bytes = Column(Integer, nullable=False)

    # Timestamp when the file was uploaded
    uploaded_at = Column(DateTime, default=datetime.utcnow)
