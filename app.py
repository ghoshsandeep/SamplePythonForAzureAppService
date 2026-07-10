from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello():
    return {
        "message": "Hello World from FastAPI!",
        "developer": "Sandeep Ghosh Technical Project Manager"
    }