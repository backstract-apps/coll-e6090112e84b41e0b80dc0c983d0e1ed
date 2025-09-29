from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_entries_id(db: Session, id: int):

    query = db.query(models.Entries)
    query = query.filter(and_(models.Entries.id == id))

    entries_one = query.first()

    entries_one = (
        (
            entries_one.to_dict()
            if hasattr(entries_one, "to_dict")
            else vars(entries_one)
        )
        if entries_one
        else entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"entries_one": entries_one},
    }
    return res


async def post_entries(db: Session, raw_data: schemas.PostEntries):
    name: str = raw_data.name
    description: str = raw_data.description
    event_date: datetime.date = raw_data.event_date

    record_to_be_added = {
        "name": name,
        "event_date": event_date,
        "description": description,
    }
    new_entries = models.Entries(**record_to_be_added)
    db.add(new_entries)
    db.commit()
    db.refresh(new_entries)
    entries_inserted_record = new_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"entries_inserted_record": entries_inserted_record},
    }
    return res


async def put_entries_id(db: Session, raw_data: schemas.PutEntriesId):
    id: int = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    event_date: datetime.date = raw_data.event_date

    query = db.query(models.Entries)
    query = query.filter(and_(models.Entries.id == id))
    entries_edited_record = query.first()

    if entries_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "event_date": event_date,
            "description": description,
        }.items():
            setattr(entries_edited_record, key, value)

        db.commit()
        db.refresh(entries_edited_record)

        entries_edited_record = (
            entries_edited_record.to_dict()
            if hasattr(entries_edited_record, "to_dict")
            else vars(entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"entries_edited_record": entries_edited_record},
    }
    return res


async def get_entries(db: Session):

    query = db.query(models.Entries)

    entries_all = query.all()
    entries_all = (
        [new_data.to_dict() for new_data in entries_all] if entries_all else entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"entries_all": entries_all},
    }
    return res


async def delete_entries_id(db: Session, id: int):

    query = db.query(models.Entries)
    query = query.filter(and_(models.Entries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        entries_deleted = record_to_delete.to_dict()
    else:
        entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"entries_deleted": entries_deleted},
    }
    return res
