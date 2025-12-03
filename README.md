## 🚀 Day 18 – Kubernetes Mini Project

Deploying a Flask + MySQL Application on Minikube Using Deployments, Services & ConfigMaps

This project demonstrates how to deploy a simple Flask web application connected to a MySQL database on a Kubernetes cluster using Minikube.


Flask App (web)  ---> talks to --->  MySQL Database
      |                                |
  Web Service (NodePort)         MySQL Service (ClusterIP)


## 📁 Project Structure

day18-kubernetes-app/
 ├── app/
 │    ├── app.py
 │    ├── requirements.txt
 │    └── Dockerfile
 ├── db/
 │    └── mysql-deployment.yaml
 ├── web-deployment.yaml
 ├── namespace.yaml
 └── README.md


## 🔧 1. Create Namespace

apiVersion: v1
kind: Namespace
metadata:
  name: devops-app

Apply:

kubectl apply -f namespace.yaml

## 🗄️ 2. MySQL Deployment + Service

File: mysql-deployment.yaml

Contains:
✔ Deployment
✔ PVC (optional)
✔ ClusterIP service
✔ Environment variables

Apply:

kubectl apply -f mysql-deployment.yaml -n devops-app

## 🌐 3. Flask Web App Deployment + Service

File: web-deployment.yaml

Includes:
✔ Deployment
✔ NodePort Service
✔ Environment variables to communicate with MySQL

Apply:

kubectl apply -f web-deployment.yaml -n devops-app


## 🐳 4. Build & Push Docker Image

Inside the app/ directory:

Build image

docker build -t yourdockerid/day18-web-app .

Push to Docker Hub

docker push yourdockerid/day18-web-app

## 🚦 5. Run the App on Minikube
Start Minikube

minikube start --addons=ingress

Check Pods

kubectl get pods -n devops-app

## 🌍 6. Access the Web App

minikube service web-service -n devops-app --url

output:

http://127.0.0.1:34419/

## 📝 7. Flask App Code (app.py)

from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route("/")
def home():
    try:
        db = mysql.connector.connect(
            host="mysql-service",
            user="root",
            password="root",
            database="devopsdb"
        )
        cursor = db.cursor()
        cursor.execute("SELECT 'Kubernetes App Working!'")
        result = cursor.fetchone()
        return f"Message from DB: {result[0]}"
    except Exception as e:
        return f"Error: {e}"

app.run(host="0.0.0.0", port=5000)


## 🎉 Result

✔ Flask App is deployed
✔ MySQL deployed with Service
✔ Pod → Service → Database communication works
✔ Running inside Minikube
✔ Exposed via NodePort
