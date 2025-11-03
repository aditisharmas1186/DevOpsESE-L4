from flask import Flask, jsonify
import random
import time
import os

app = Flask(__name__)

# Simulate IoT sensor data
sensor_data = {
    "temperature": 0,
    "humidity": 0,
    "pressure": 0,
    "device_id": "sensor-001"
}

@app.route('/')
def home():
    return jsonify({"message": "IoT Sensor API is running!", "status": "healthy"})

@app.route('/sensor-data')
def get_sensor_data():
    # Simulate some CPU work
    result = 0
    for i in range(100000):  # This creates CPU load
        result += i * i
    
    # Generate random sensor data
    sensor_data["temperature"] = round(random.uniform(20.0, 35.0), 2)
    sensor_data["humidity"] = round(random.uniform(30.0, 80.0), 2)
    sensor_data["pressure"] = round(random.uniform(980.0, 1020.0), 2)
    
    return jsonify(sensor_data)

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "pod": os.getenv('HOSTNAME', 'unknown')})

@app.route('/heavy-work')
def heavy_work():
    # This endpoint uses more CPU to trigger autoscaling
    start_time = time.time()
    
    # Simulate heavy computation
    result = 0
    for i in range(5000000):  # Even more CPU load!
        result += i * i
    
    processing_time = time.time() - start_time
    
    return jsonify({
        "message": "Heavy work completed!",
        "computation_result": result % 1000000,
        "processing_time_seconds": round(processing_time, 2),
        "pod": os.getenv('HOSTNAME', 'unknown')
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)