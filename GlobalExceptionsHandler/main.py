from fastapi import FastAPI 
from fastapi import Request
from fastapi.responses import JSONResponse

# from coustom_handler import globle_exception_handler


app = FastAPI()

@app.exception_handler(Exception)
async def globle_exception_handler(req:Request,exc:Exception):
    print(f"this is actual error :-- {exc}")

    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "Internal server error",
            "detail": "Something went wrong. Please try again later."
        }
    )


@app.get("/test")
def test(value : int):
    result = 10 / value
    return {"result": result}

# -------------------------------------------------------------------------------------------

class UserNoteFound(Exception):
    pass

@app.exception_handler(UserNoteFound)
async def UsernotFoundHandler(request,exc):
    print(f"this is coustom exception hanlder !!!")


    return JSONResponse(
        status_code=404,
        content= {"message": str(exc)}
    )
# -------------------------------------------------------------------------------------------


class ValueEror(Exception):
    pass

@app.exception_handler(ValueEror)
async def ValueError(req,exc):
    return JSONResponse(
        status_code=401,
        content={
            "message": str(exc)
        }
    )

@app.get("/test2")
def test2(value : int):
    if value != 0:
        result = 10 / value
        return {"result": result}

    raise UserNoteFound(f"Please Enter Correct Value {value}")


@app.get("/payment/{amount}")
def payment(amount:int):
    if amount <= 0:
        print("ok")
        raise ValueEror("Please Enter Correct Amount!!!")
    return {
        "amount": amount,
        "status": "Payment successful"
    }



def login(username, password):

    if username == "admin" and password == "admin123":
        return {"message": "Login successful"}

    return {"message": "Invalid credentials"}
