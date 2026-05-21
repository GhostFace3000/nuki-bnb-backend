from fastapi import FastAPI, HTTPException
import datetime
from nuki_client import NukiClient

app = FastAPI()

nuki = NukiClient()

# =========================
# DATABASE SIMULATO
# =========================

tokens = {
    "ABC123": {
        "start": datetime.datetime(2026, 5, 21, 15, 0),
        "end": datetime.datetime(2026, 5, 22, 11, 0),
        "uses": 0,
        "max_uses": 10
    }
}

# =========================
# HEALTH CHECK
# =========================

@app.get("/")
def home():
    return {"status": "OK", "system": "Nuki B&B Cloud Ready"}

# =========================
# OPEN DOOR CORE
# =========================

@app.get("/open/{token}")
def open_door(token: str):

    if token not in tokens:
        raise HTTPException(status_code=404, detail="Token non valido")

    data = tokens[token]
    now = datetime.datetime.now()

    if not (data["start"] <= now <= data["end"]):
        raise HTTPException(status_code=403, detail="Token fuori orario")

    if data["uses"] >= data["max_uses"]:
        raise HTTPException(status_code=403, detail="Limite accessi raggiunto")

    # =========================
    # CHIAMATA NUKI (SIMULATA ORA)
    # =========================

    result = nuki.open_door()

    data["uses"] += 1

    return {
        "token": token,
        "uses": data["uses"],
        "nuki_result": result
    }