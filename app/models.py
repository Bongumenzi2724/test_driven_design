from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column
from sqlalchemy import String,Integer,DateTime,func,UniqueConstraint

class Base(DeclarativeBase):
    pass

class Books(Base):
    __tablename__="books"
    __table_args__=(UniqueConstraint("title","author",name="uq_books_title_author"))
    id:Mapped[int]=mapped_column(Integer,primary_key=True,index=True)
    title:Mapped[str]=mapped_column(String(200),nullable=False)
    author:Mapped[str]=mapped_column(String(200),nullable=False)
    created_at:Mapped["DateTime"]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    updated_at:Mapped["DateTime"]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)



