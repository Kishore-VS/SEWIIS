"""
Data Upload Router
==================
Provides endpoints for uploading new student datasets (CSV/Parquet),
validating structure, and listing upload history.
"""

import os
import json
import shutil
from datetime import datetime, timezone
from typing import List, Dict, Any
from fastapi import APIRouter, UploadFile, File, HTTPException, Form
from pydantic import BaseModel
import pandas as pd

router = APIRouter(prefix="/data", tags=["data-upload"])

UPLOAD_DIR = "data/raw"
UPLOAD_LOG = "data/metadata/upload_history.json"


class UploadRecord(BaseModel):
    filename: str
    original_name: str
    uploaded_at: str
    rows: int
    columns: int
    size_bytes: int
    column_names: List[str]
    status: str


class UploadHistoryResponse(BaseModel):
    total_uploads: int
    uploads: List[UploadRecord]


class UploadPreviewResponse(BaseModel):
    filename: str
    rows: int
    columns: int
    size_bytes: int
    column_names: List[str]
    dtypes: Dict[str, str]
    sample_rows: List[Dict[str, Any]]
    missing_summary: Dict[str, int]
    status: str
    message: str


def _ensure_dirs():
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    os.makedirs(os.path.dirname(UPLOAD_LOG), exist_ok=True)


def _load_history() -> List[Dict[str, Any]]:
    if not os.path.exists(UPLOAD_LOG):
        return []
    with open(UPLOAD_LOG, "r", encoding="utf-8") as f:
        return json.load(f)


def _save_history(records: List[Dict[str, Any]]):
    _ensure_dirs()
    with open(UPLOAD_LOG, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, default=str)


@router.post("/upload", response_model=UploadPreviewResponse)
async def upload_dataset(file: UploadFile = File(...)):
    """
    Upload a CSV or Parquet file to the data/raw directory.
    Returns a preview with schema validation and sample rows.
    """
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided.")

    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in (".csv", ".parquet", ".xlsx", ".xls"):
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type '{ext}'. Accepted: .csv, .parquet, .xlsx, .xls"
        )

    _ensure_dirs()

    # Generate unique filename with timestamp
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    safe_name = file.filename.replace(" ", "_")
    stored_name = f"{timestamp}_{safe_name}"
    file_path = os.path.join(UPLOAD_DIR, stored_name)

    # Save uploaded file
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save file: {str(e)}")

    # Read and validate
    try:
        if ext == ".csv":
            df = pd.read_csv(file_path, nrows=500, encoding="utf-8")
            df_full = pd.read_csv(file_path, encoding="utf-8")
        elif ext == ".parquet":
            df = pd.read_parquet(file_path)
            df_full = df
        elif ext in (".xlsx", ".xls"):
            df = pd.read_excel(file_path, nrows=500)
            df_full = pd.read_excel(file_path)
        else:
            df = pd.DataFrame()
            df_full = df
    except Exception as e:
        os.remove(file_path)
        raise HTTPException(status_code=422, detail=f"Failed to parse file: {str(e)}")

    total_rows = len(df_full)
    total_cols = len(df_full.columns)
    file_size = os.path.getsize(file_path)
    col_names = df_full.columns.tolist()

    # Missing value summary
    missing = df_full.isnull().sum()
    missing_summary = {col: int(count) for col, count in missing.items() if count > 0}

    # Sample rows (first 10)
    sample = df.head(10).fillna("").to_dict("records")
    # Convert all values to strings for JSON safety
    clean_sample = []
    for row in sample:
        clean_row = {}
        for k, v in row.items():
            try:
                if pd.isna(v):
                    clean_row[k] = None
                else:
                    clean_row[k] = v
            except (TypeError, ValueError):
                clean_row[k] = str(v)
        clean_sample.append(clean_row)

    # Data type summary
    dtypes = {col: str(dtype) for col, dtype in df_full.dtypes.items()}

    # Save to upload history
    record = {
        "filename": stored_name,
        "original_name": file.filename,
        "uploaded_at": datetime.now(timezone.utc).isoformat(),
        "rows": total_rows,
        "columns": total_cols,
        "size_bytes": file_size,
        "column_names": col_names,
        "status": "uploaded"
    }

    history = _load_history()
    history.insert(0, record)
    _save_history(history)

    return UploadPreviewResponse(
        filename=stored_name,
        rows=total_rows,
        columns=total_cols,
        size_bytes=file_size,
        column_names=col_names,
        dtypes=dtypes,
        sample_rows=clean_sample,
        missing_summary=missing_summary,
        status="success",
        message=f"Successfully uploaded '{file.filename}' — {total_rows:,} rows × {total_cols} columns."
    )


@router.get("/history", response_model=UploadHistoryResponse)
def get_upload_history():
    """Returns a list of all previously uploaded datasets."""
    history = _load_history()
    return UploadHistoryResponse(
        total_uploads=len(history),
        uploads=[UploadRecord(**r) for r in history]
    )


@router.delete("/uploads/{filename}")
def delete_uploaded_file(filename: str):
    """Remove a previously uploaded dataset from the server."""
    file_path = os.path.join(UPLOAD_DIR, filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail=f"File '{filename}' not found.")

    os.remove(file_path)

    # Update history
    history = _load_history()
    history = [r for r in history if r["filename"] != filename]
    _save_history(history)

    return {"status": "deleted", "filename": filename}
