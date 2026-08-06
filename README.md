# 🚀 Cloud-Native Centralized Logging Platform

A cloud-native centralized logging platform built using AWS ECS Fargate, Amazon ECR, CloudWatch, Docker, Python Flask and AWS CodeBuild.

---

# 📸 Project Preview

## 🖥️ Running Application
![Running Application](screenshots/application.png)

## ☁️ Amazon ECS Service
![Amazon ECS Service](screenshots/ecs.png)

## 📊 Amazon CloudWatch Logs
![Amazon CloudWatch Logs](screenshots/cloudwatch.png)

## 📦 Amazon ECR Repository
![Amazon ECR Repository](screenshots/ecr.png)

## ⚙️ AWS CodeBuild
![AWS CodeBuild](screenshots/codebuild.png)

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