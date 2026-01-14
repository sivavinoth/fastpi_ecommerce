from fastapi import FastAPI
from pydantic import BaseModel,Field
from enum import Enum
import logging
import re
from typing import Annotated
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi import Request
from fastapi import HTTPException
from fastapi import status

logging.basicConfig(level=logging.INFO , format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Defineing the  loggers
logger.info("Logger initialized")
logger.error("Logger initialized")
logger.warning("Logger initialized")
logger.debug("Logger initialized")

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}
# Order model creation 


class Orderstatus(str , Enum):
    dispatched ="dispatched"
    arriving = "arriving"
    delivered = "delivered"

class CreateOrder(BaseModel):

    customer_name: str = Field(min_length=1, pattern=r"^[a-zA-Z ]+$")
    quantity: int = Field(gt=0)
    price: float = Field(gt=0)
    orderstatus: Orderstatus

order_db = {}
order_db_counter = 1

# This is the post request for creating the order
@app.post("/order" ,status_code=status.HTTP_201_CREATED)
async def create_order(order : CreateOrder):
    logger.info("The order is created")
    global order_db_counter

    new_order = {
        "order_id":order_db_counter,
        "customer_name":order.customer_name,
        "quantity":order.quantity,
        "price":order.price,
        "order_status":order.orderstatus.value
    }

    order_db[order_db_counter] = new_order
    order_db_counter += 1
    return new_order

# This is the get request for getting the order by order id It get only one order at the time

@app.get("/order/{order_id}")
async def get_order(order_id : int , ):
    if order_id not in order_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND , detail="Order not found")
    return order_db[order_id]

# This is the get request for getting the order by quality It get all the orders at the time
@app.get("/orders")
async def get_all_orders(order_status: Orderstatus = Orderstatus.dispatched):
   
    if not order_db:
        return[]
        
    if order_status :
        return [
    order for order in order_db.values()
    if order["order_status"] == order_status.value
]

    return list(order_db.values())

@app.get("/length")
async def get_length():
    return {"The total number of orders":len(order_db)}
    

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    logger.error("Validation error: %s", exc.errors())
    return JSONResponse(
        status_code=422,
        content={
            "error": "Validation error",
            "details": exc.errors()
        }
    )


