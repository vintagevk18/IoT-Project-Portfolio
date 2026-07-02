import paho.mqtt.client as mqtt,random,time,json
c=mqtt.Client(); c.connect("localhost",1883,60)
while True:
 d={"temperature":round(random.uniform(20,40),2),"humidity":round(random.uniform(40,80),2)}
 c.publish("iot/sensor",json.dumps(d)); print(d); time.sleep(2)
