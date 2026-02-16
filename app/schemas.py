from pydantic import Field,ConfigDict,BaseModel


class BookBase(BaseModel):
    title:str=Field(min_length=1,max_length=100)
    author:str=Field(min_length=1,max_length=100)


class BookCreate(BookBase):
    pass

class BookUpdate(BaseModel):
    title:str | None=Field(min_length=1,max_length=200)
    author:str | None=Field(min_length=1,max_length=200)



class BookOut(BookBase):
    model_config=ConfigDict(from_attributes=True)
    id:int

    

