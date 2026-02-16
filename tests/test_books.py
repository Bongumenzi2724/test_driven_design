#client should never be imported, pytest will find client by itself
from .conf_test import client

#test for create book

def test_create_book(client):
    create_book=client.post("/books",json={"title":"The 48 Laws Of Power","author":"Robert Greene"})
    book_id=create_book.json["id"]
    get=client.get(f"/books/{book_id}")
    assert create_book.status_code==201
    assert get.status_code==200
    assert get.json["title"]=="The 48 Laws Of Power"
    assert get.json()["author"]=="Robert Greene"

#test for get single book

def test_get_single_book(client):
    #create the book
    create_book=client.post("/books",json={"title":"The Great Expactations","author":"Charles Dickens"})
    book_id=create_book.json["id"]
    #get the book
    get_book=client.get(f"/books/{book_id}")
    assert get_book.status_code==200
    assert get_book.json()["title"]=="The Great Expactations"
    assert get_book.json()["author"]=="Charles Dickens"

#test for getting the whole list of book
def test_get_all_books(client):
    create_books1=client.post("/books",json={"title":"The Greate Expactations","author":"Charles Dickens"})
    create_books2=client.post("/books",json={"title":"The 48 Laws Of Power","author":"Robert Greene"})
    get_all_books=client.get("/books")
    assert isinstance(create_books1.json()["id"],int)
    assert isinstance(create_books2.json()["id"],int)
    assert get_all_books.status_code==200
    assert len(get_all_books.json())==2

#test for updating a single book

def test_update_single_book(client):
    #create the book
    book_one=client.post("/books",json={"title":"The Book Of 5 Ring","author":"Robert Greene"})
    book_id=book_one.json()["id"]
    #run the patch request
    book_author=client.patch(f"/books/{book_id}",json={"author":"Miyomoto Musashi"})
    #update the title
    book_title=client.patch(f"/books/{book_id}",json={"title":"The Book Of 5 Rings"})
    assert book_author.status_code==200
    assert book_title.status_code==200
    assert book_author.json()["author"]=="Miyomoto Musashi"
    assert book_title.json()["title"]=="The Book Of 5 Rings"

#test delete book route
def test_delete_book(client):
    #create the book resource
    book_resource=client.post("/books",json={"title":"The Laws Of Human Nature","author":"Robert Greene"})
    book_id=book_resource.json()["id"]
    #delete request
    delete_book_req=client.delete(f"/books/{book_id}")
    get_single_book=client.get(f"/books/{book_id}")
    assert delete_book_req.status_code==202
    assert get_single_book.status_code==404





