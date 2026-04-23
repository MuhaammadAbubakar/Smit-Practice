from fastapi import FastAPI

app = FastAPI()

@app.get("/ToRead")
def read():
 return{"message":"To Read the items"}

@app.post("/ToCreate")
def create():
 return{"message":"To Create the items"}
 
@app.post ("to create") 
def ToCreate():
    return {"message":"To Create the items"}