from fastapi import FastAPI
from pydantic import BaseModel
from enum import Enum
import logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

app = FastAPI()

@app.get("/")
async def  root():
    return{"message : first api"}


@app.get("/users/me")
async def create_user():
    return{"message : user fetched"}

@app.get("/users/{user_id}")
async def create_user(user_id :int):
    return{"message ": user_id,  "information" : "user fetched for particular person"}


@app.get("/items/{item_id}")
async def read_item(item_id :str):
    return{"item_ids": item_id}


class Itemtype(str,Enum):
    phones = "phone"
    laptop = "laptop"
    ram = "ram"
    

@app.get("/products/{product_type}")
async def read_item(product_type : Itemtype):
    # return{"product_type": product_type}

    try:
        if product_type in Itemtype:
            logging.info("----------Product type fetched successfully----------")
            return{"product_type": product_type}
            
        else:
            logging.error("----------Invalid product type----------")
            return{"error": "Invalid product type"}

    except Exception as e:
        logging.error("----------Error fetching product type: %s----------", str(e))
        return{"error": str(e)}


fake_db = [{"items_id": "phone"}, {"items_id": "laptop"}, {"items_id": "ram"}]

@app.get("/items")
async def read_items(skip : int = 0, limit : int = 10):
    return fake_db[skip : skip + limit]

@app.get("/test")
async def tests(item_id : str , needs :str ):
    return{"item_id": 123 , "needs": "food"}

class Item(BaseModel):
    name : str
    price : float
    

@app.post("/posting/")
async def create_item(Item : Item):
    return Item
