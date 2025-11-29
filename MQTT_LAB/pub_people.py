import paho.mqtt.client as mqtt
import time
import random

client = mqtt.Client()
client.connect("localhost", 1883, 60)

while True:
    value = random.randint(0, 20)
    message = f"people={value} | ID: 12112145"
    client.publish("lab/people", message)
    time.sleep(2)
