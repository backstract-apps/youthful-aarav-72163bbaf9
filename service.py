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


async def get_students_id(db: Session, id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))

    students_one = query.first()

    students_one = (
        (
            students_one.to_dict()
            if hasattr(students_one, "to_dict")
            else vars(students_one)
        )
        if students_one
        else students_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_one": students_one},
    }
    return res


async def get_students(db: Session):

    query = db.query(models.Students)

    students_all = query.all()
    students_all = (
        [new_data.to_dict() for new_data in students_all]
        if students_all
        else students_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_all": students_all},
    }
    return res


async def put_students_id(db: Session, raw_data: schemas.PutStudentsId):
    id: int = raw_data.id
    name: str = raw_data.name
    email: str = raw_data.email
    date: datetime.date = raw_data.date
    address: str = raw_data.address

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))
    students_edited_record = query.first()

    if students_edited_record:
        for key, value in {
            "id": id,
            "date": date,
            "name": name,
            "email": email,
            "address": address,
        }.items():
            setattr(students_edited_record, key, value)

        db.commit()
        db.refresh(students_edited_record)

        students_edited_record = (
            students_edited_record.to_dict()
            if hasattr(students_edited_record, "to_dict")
            else vars(students_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_edited_record": students_edited_record},
    }
    return res


async def delete_students_id(db: Session, id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        students_deleted = record_to_delete.to_dict()
    else:
        students_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_deleted": students_deleted},
    }
    return res


async def post_students(db: Session, raw_data: schemas.PostStudents):
    name: str = raw_data.name
    email: str = raw_data.email
    date: str = raw_data.date
    address: str = raw_data.address

    record_to_be_added = {
        "date": date,
        "name": name,
        "email": email,
        "address": address,
    }
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    students_inserted_record = new_students.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_inserted_record": students_inserted_record},
    }
    return res


async def get_test(db: Session, name: str):

    record_to_be_added = {"name": name}
    new_test = models.Test(**record_to_be_added)
    db.add(new_test)
    db.commit()
    db.refresh(new_test)
    add_a_record = new_test.to_dict()

    try:
        fruits = ["apple", "banana", "cherry", "mango"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    user_list = []  # Creating new list

    # Get the length of the list 'fruits'
    no_of_fruits = len(fruits)

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"add_a_record": add_a_record},
    }
    return res
