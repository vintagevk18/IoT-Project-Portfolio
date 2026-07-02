from flask import Flask,render_template,jsonify
import csv,os
app=Flask(__name__)
@app.route('/')
def i(): return render_template('index.html')
@app.route('/data')
def d():
 t=[];h=[]
 if os.path.exists('data/sensor_data.csv'):
  for r in csv.DictReader(open('data/sensor_data.csv')):
   t.append(float(r['temperature']));h.append(float(r['humidity']))
 return jsonify({'temperature':t[-20:],'humidity':h[-20:],'alert':'High Temperature!' if t and t[-1]>35 else ''})
app.run()
