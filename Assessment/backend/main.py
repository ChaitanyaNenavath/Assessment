from fastapi import FastAPI, Header, HTTPException
import json
import os
from dotenv import load_dotenv

from database import conn, cursor
from negotiate import negotiate
from fmcsa import verify_carrier

load_dotenv()

API_KEY = os.getenv("API_KEY")

app = FastAPI(title="HappyRobot Carrier API")

def auth(key):

    if key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid API Key"
        )

@app.get("/")
def health():

    return {
        "status": "running"
    }

@app.get("/loads")
def loads(x_api_key:str=Header(...)):

    auth(x_api_key)

    with open("loads.json") as f:
        return json.load(f)

@app.get("/verify-carrier/{mc_number}")
def carrier(
    mc_number:str,
    x_api_key:str=Header(...)
):

    auth(x_api_key)

    return verify_carrier(mc_number)

@app.post("/negotiate")
def negotiation(
    load_id:str,
    offer:float,
    x_api_key:str=Header(...)
):

    auth(x_api_key)

    with open("loads.json") as f:

        loads = json.load(f)

    load = next(
        x for x in loads
        if x["load_id"] == load_id
    )

    return negotiate(
        load["loadboard_rate"],
        offer
    )

@app.post("/record-call")
def record(
    mc_number:str,
    load_id:str,
    outcome:str,
    sentiment:str,
    final_rate:float,
    x_api_key:str=Header(...)
):

    auth(x_api_key)

    cursor.execute(
        """
        INSERT INTO calls(
        mc_number,
        load_id,
        outcome,
        sentiment,
        final_rate
        )
        VALUES(?,?,?,?,?)
        """,
        (
            mc_number,
            load_id,
            outcome,
            sentiment,
            final_rate
        )
    )

    conn.commit()

    return {
        "saved": True
    }