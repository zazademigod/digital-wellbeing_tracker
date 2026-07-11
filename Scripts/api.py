from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3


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
            return {"status": "success", "action": f"SEND NUDGE: Time to take a quick break from {data.category}"}
        else:
            return {"status": "success", "action": "No action"}
    else:
        return {"status": "success", "action": "No action needed"}
    
#Function to connect to he database
def get_db_connection():
    connection =sqlite3.connect("../data/wellbeing.db")
    #formating data rows like python dictionaries for easy access
    connection.row_factory = sqlite3.Row
    return connection

@app.get("/intervention/{user_id}")
def get_user_interention(user_id: int):
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM user_usage WHERE user_ID = ?", (user_id,))

    #fetching all records for the user
    user_data = cursor.fetchall()
    connection.close()

    #Handling situation where user data is missiong
    if not user_data:
        raise HTTPException(status_code = 404, detail="user not found")
    
    #Returning the data as a clean JSON
    return [dict(row) for row in user_data]