from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/entries/id/')
async def get_entries_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_entries_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/entries/')
async def post_entries(raw_data: schemas.PostEntries, db: Session = Depends(get_db)):
    try:
        return await service.post_entries(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/entries/id/')
async def put_entries_id(raw_data: schemas.PutEntriesId, db: Session = Depends(get_db)):
    try:
        return await service.put_entries_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/entries/')
async def get_entries(db: Session = Depends(get_db)):
    try:
        return await service.get_entries(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/entries/id/')
async def delete_entries_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_entries_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

