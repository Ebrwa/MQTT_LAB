import paho.mqtt.client as mqtt
import time
import random

client = mqtt.Client()
client.connect("localhost", 1883, 60)

while True:
    value = random.randint(20, 35)
    message = f"temperature={value} | ID: 12112145"
    client.publish("lab/temperature", message)
    time.sleep(2)
