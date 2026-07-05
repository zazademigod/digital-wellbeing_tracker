from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title = "Digital Wellbeing Tracker API")

#defining formats of data to expect
class UserUsage(BaseModel):
    category: str
    minutes: int
    risk_label: str

#creation of endpoints(URL connection point)
@app.post("/evaluate-usage")
def evaluate_usage(data: UserUsage):

    #inserting the intervention logic we already built in alert_engine.py
    if data.risk_label == 'High usage':
        if data.minutes > 240:
            return {"status": "success", "action": f"BLOCK APP: {data.category} limit has been exceeded"}
        else:
            return {"status": "success", "action": "SEND WARNING: Approaching severe addiction limit"}
    elif data.risk_label == "Moderate usage":
        if data.minutes > 120:
            return {"status": "success", "action": f"SEND NUDGE: Time to take a quick break from {data.caegory}"}
        else:
            return {"status": "success", "action": "No action"}
    else:
        return {"status": "success", "action": "No action needed"}
    
    