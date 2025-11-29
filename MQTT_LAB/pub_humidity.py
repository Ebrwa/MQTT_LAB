import paho.mqtt.client as mqtt
import time
import random

client = mqtt.Client()
client.connect("localhost", 1883, 60)

while True:
    value = random.randint(30, 90)
    message = f"humidity={value} | ID: 12112145"
    client.publish("lab/humidity", message)
    time.sleep(2)
