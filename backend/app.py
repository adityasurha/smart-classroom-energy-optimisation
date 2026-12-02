from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime
import random
app=Flask(__name__); CORS(app)
data={"room":"A101","occupancy":True,"temperature":29.4,"light":620,"power":185,"energy_today":3.42,"lights":False,"fan":True,"estimated_saving":18.40}
@app.get("/api/sensor-data")
def get_data():
    data["temperature"]=round(random.uniform(27.5,30.5),1); data["light"]=random.randint(450,750)
    if not data["occupancy"]: data["lights"]=False; data["fan"]=False; data["power"]=0
    else:
        data["lights"]=data["light"]<500; data["fan"]=data["temperature"]>=28
        data["power"]=(60 if data["lights"] else 0)+(75 if data["fan"] else 0)
    data["timestamp"]=datetime.now().isoformat()
    return jsonify(data)
@app.post("/api/sensor-data")
def post_data():
    incoming=request.get_json(silent=True) or {}
    for k in {"room","occupancy","temperature","light","power","energy_today"}:
        if k in incoming:data[k]=incoming[k]
    return jsonify({"message":"Sensor data received","data":data})
@app.get("/")
def home(): return "EcoCampus backend is running."
if __name__=="__main__": app.run(port=5000,debug=True)
