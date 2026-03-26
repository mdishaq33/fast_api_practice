from fastapi import FastAPI

app1 = FastAPI()

@app1.get("/hello")
def hello():
    return {"message": "Hello Anas and welcome to FastAPI!"}