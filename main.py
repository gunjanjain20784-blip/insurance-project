from flask import Flask,render_template,request
import numpy as np
import joblib

app=Flask(__name__)

model=joblib.load('insurance_model_joblib')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/predict')
def project():
    return render_template('project.html')


@app.route('/predict',methods=['POST'])
def predict():

    age=int(request.form['age'])
    bmi=float(request.form['bmi'])
    children=int(request.form['children'])
    smoker=int(request.form['smoker'])

    data=[[age,bmi,children,smoker]]

    prediction=model.predict(data)

    return render_template('project.html',prediction=prediction[0])


if __name__=='__main__':
    app.run(debug=True)