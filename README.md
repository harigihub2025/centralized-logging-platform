# Cloud-Native Centralized Logging and Application Deployment Platform on AWS

## Project Overview

This project demonstrates an end-to-end cloud-native application deployment workflow using AWS managed services. A Flask application is containerized using Docker, built automatically with AWS CodeBuild, stored in Amazon Elastic Container Registry (ECR), and deployed on Amazon ECS Fargate. Amazon CloudWatch is used for monitoring and log collection.

---

## Architecture

GitHub
↓
AWS CodeBuild
↓
Amazon ECR
↓
Amazon ECS (Fargate)
↓
Flask Application
↓
Amazon CloudWatch

---

## Technologies Used

- Python (Flask)
- Docker
- Git & GitHub
- AWS CodeBuild
- Amazon Elastic Container Registry (ECR)
- Amazon ECS (Fargate)
- Amazon CloudWatch
- IAM

---

## Features

- Containerized Flask Application
- Automated Docker Image Build
- Image Storage in Amazon ECR
- Deployment using Amazon ECS Fargate
- CloudWatch Monitoring
- Cloud-Native Architecture

---

## Project Workflow

1. Develop the application.
2. Push source code to GitHub.
3. Build Docker image using AWS CodeBuild.
4. Push Docker image to Amazon ECR.
5. Deploy the container on Amazon ECS Fargate.
6. Access the application using the public IP.
7. Monitor logs using Amazon CloudWatch.

---

## Skills Demonstrated

- Cloud-Native Application Deployment
- Containerization with Docker
- AWS Container Services
- CI/CD Fundamentals
- Infrastructure Automation
- Cloud Monitoring

---

## Future Enhancements

- AWS CodePipeline Integration
- Application Load Balancer (ALB)
- Custom Domain using Route 53
- HTTPS using AWS Certificate Manager
- AI-based Log Analysis
- Automated Deployment Pipeline

---

## Author

Hariharan