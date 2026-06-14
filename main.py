from fastapi import FastAPI, HTTPException

bd = {
    "123456789": {
        "key": "amfi-44dFKj3"
    }
}

bd_ai = {
    "amfi-44dFKj3": {
        "Amfibia Nano": 30,
        "Amfibia Uno": 1,
        "Amfibia Nano 2": 15,
        "Amfibia Pro": 3,
        "Amfibia Pro 2": 1
    }
}

app = FastAPI()

@app.get("/amfibia/res/{user_id_telegram}/{key}/{model}")
def ai_send(user_id_telegram: str, key: str, model: str):

    if user_id_telegram not in bd:
        raise HTTPException(status_code=404, detail="id")
        
    key_amfi = bd[user_id_telegram]["key"]
    
    if key_amfi != key:
        raise HTTPException(status_code=403, detail="verification key") 
        
    if key_amfi not in bd_ai:
        raise HTTPException(status_code=404, detail="verification key")
        
    if model not in bd_ai[key_amfi]:
        raise HTTPException(status_code=404, detail="model")

    if bd_ai[key_amfi][model] <= 0:
        raise HTTPException(status_code=403, detail="limit model")
    
    return {"text": "ok"}


@app.get("/amfibia/main")
def main():
    return {
        "code": "<h1>hi</h1>"
    }