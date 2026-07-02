import paho.mqtt.client as mqtt,json,csv,sqlite3,os
os.makedirs("data",exist_ok=True)
db=sqlite3.connect("data/sensor_data.db");cur=db.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS sensor(temp REAL,hum REAL)")
csvf="data/sensor_data.csv"
if not os.path.exists(csvf):
 open(csvf,"w").write("temperature,humidity\n")
def on_message(c,u,m):
 d=json.loads(m.payload.decode())
 with open(csvf,"a") as f:f.write(f"{d['temperature']},{d['humidity']}\n")
 cur.execute("INSERT INTO sensor VALUES(?,?)",(d["temperature"],d["humidity"]));db.commit()
cl=mqtt.Client();cl.on_message=on_message;cl.connect("localhost",1883,60);cl.subscribe("iot/sensor");cl.loop_forever()
