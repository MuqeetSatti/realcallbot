from fastapi import FastAPI
from call.call_flow import CallEngine

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Real Call Center Bot Running"}

@app.get("/start-call")
def start_call():
    engine = CallEngine()
    engine.start_call()
    return {"status": "Call started"}