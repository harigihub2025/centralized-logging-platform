# 🚀 Cloud-Native Centralized Logging Platform

A cloud-native centralized logging platform built using AWS ECS Fargate, Amazon ECR, CloudWatch, Docker, Python Flask and AWS CodeBuild.

---

# 📸 Project Preview

## 🖥️ Running Application
![Running Application](screenshots/application-running.png)

## ☁️ Amazon ECS Service
![ECS Service](screenshots/ecs-service.png)

## 📊 Amazon CloudWatch Logs
![CloudWatch Logs](screenshots/cloudwatch-logs.png)

## 🐳 Amazon ECR Repository
![Amazon ECR](screenshots/ecr.png)

## ⚙️ AWS CodeBuild
![CodeBuild](screenshots/codebuild-success.png)

## 🏗️ ECS Cluster
![ECS Cluster](screenshots/ecs-cluster.png)

---

# 📌 Project Overview

This project demonstrates deployment of a Dockerized Flask application on Amazon ECS Fargate with centralized log monitoring using Amazon CloudWatch.

## 🛠️ Technologies Used

- AWS ECS (Fargate)
- Amazon ECR
- Amazon CloudWatch
- AWS CodeBuild
- Docker
- Python Flask
- GitHub

## 🏛️ Architecture

GitHub → CodeBuild → Amazon ECR → Amazon ECS Fargate → CloudWatch Logs

## ✨ Features

- Dockerized Flask Application
- ECS Fargate Deployment
- Amazon ECR Image Repository
- Centralized CloudWatch Logging
- CI/CD using CodeBuild
- Real-time Monitoring
- Error Logging
- Public Application Access

## 📂 Project Structure

```text
app/
├── app.py
├── Dockerfile
├── requirements.txt
└── application.log

screenshots/
README.md
buildspec.yml
```

## 📸 All Screenshots

- GitHub Repository
- Amazon ECR
- AWS CodeBuild
- ECS Cluster
- Task Definition
- ECS Service
- Running Task
- Flask Application
- CloudWatch Logs
- CloudWatch Error Logs

## 🚀 Future Enhancements

- AWS CodePipeline
- Application Load Balancer
- Route 53
- HTTPS (ACM)
- SNS Notifications