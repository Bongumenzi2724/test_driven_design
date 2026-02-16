from fastapi import APIRouter,status,Depends
from sqlalchemy.orm import Session
from typing import List
from . import crud
from .models import Base
from .db import get_db
from .schemas import BookCreate,BookOut,BookUpdate

api_router=APIRouter(prefix="/books",default="Books")

@api_router.post("",status_code=status.HTTP_201_CREATED)

def create_book(payload:BookCreate,db:Session=Depends(get_db)):
    return crud.create_book(db,payload=payload)

@api_router.get("",status_code=status.HTTP_200_OK)
def get_all_book(db:Session=Depends(get_db)):
    return crud.get_books_list(db)


@api_router.get("/{book_id}",status_code=status.HTTP_200_OK)
def get_book(book_id:int,db:Session=Depends(get_db)):
    return crud.get_single_book(db,book_id)

@api_router.patch("/{id}",status_code=status.HTTP_200_OK)
def update_book(id:int,payload:BookUpdate,db:Session=Depends(get_db)):
    return crud.update_book(db,id,payload=payload)

@api_router.delete("/{book_id}",status_code=status.HTTP_202_ACCEPTED)
def delete_book(book_id:int,db:Session=Depends(get_db)):
    return crud.delete_book(db,book_id=book_id)