from schemas import BookCreate,BookOut,BookUpdate
from fastapi import HTTPException,status
from sqlalchemy import select
from sqlalchemy.orm import Session
from .models import Books
from typing import List

def create_book(db:Session,payload:BookCreate)->Books:
    existing_book=db.execute(select(Books).where(Books.title==payload.title)).scalar_one_or_none()
    if existing_book is not None:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail=f"The requested book resource already exists")
    new_book=Books(title=payload.title,author=payload.author)
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book


def get_single_book(db:Session,book_id:int)->Books:
    new_book=db.execute(select(Books).where(Books.id==book_id)).scalar_one_or_none()
    if new_book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Book resource does not exist")
    
    return new_book

def delete_book(db:Session,book_id:int)->None:
    delete_book=db.execute(select(Books).where(Books.id==book_id)).scalar_one_or_none()
    if delete_book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"The requested book:{book_id} does not exist")
    db.delete(delete_book)
    db.commit()



def get_books_list(db:Session,skip:int=0,limit:int=50)->List[Books]:
    limit=min(limit,200)
    stmt=select(Books).offset(skip).limit(limit).order_by(Books.id.desc())
    return db.execute(stmt).scalars().all()

def update_book(db:Session,id:int,payload:BookUpdate)->Books:
    book=db.get(Books,id)
    if payload.title is not None:
        book.title=payload.title
    
    if payload.author is not None:
        book.author=payload.author
    
    if not payload.author and not payload.title:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="empty payloads do not work")
    
    db.add(book)
    db.commit()
    return db.refresh(book)

