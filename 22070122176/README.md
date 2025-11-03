# Jenkins CI/CD Pipeline for Portfolio Website

## Project Overview
This project demonstrates a complete CI/CD (Continuous Integration/Continuous Deployment) pipeline using Jenkins to automatically deploy a portfolio website. Every git push triggers an automated build and deployment process.

## Assignment Details
- **PRN:** 22070122176
- **Name:** Samidha Manjrekar
- **Lab:** DevOps Lab ESE L4
- **Technologies:** Jenkins, Docker, GitHub, nginx

## Features Implemented
**Complete CI/CD Pipeline** - Automated from code push to deployment  
**Jenkins Integration** - Freestyle project with SCM polling  
**Docker Containerization** - nginx-based web server  
**Automated Deployment** - Zero manual intervention required  
**Zero-Downtime Updates** - Seamless container replacement  
**Portfolio Website** - Responsive HTML/CSS site  

## Access Points
- **Jenkins Dashboard:** http://localhost:8080
- **Portfolio Website:** http://localhost:8081

## Pipeline Results
- **Build Time:** ~14 seconds
- **Deployment Frequency:** Automatic on every git push

## Learning Outcomes
1. Jenkins CI/CD pipeline setup and configuration
2. Docker containerization and image management
3. GitHub integration with automated triggers
4. Zero-downtime deployment strategies
5. Infrastructure as Code principles

## Workflow
1. Developer edits `index.html`
2. `git add . && git commit -m "update" && git push`
3. Jenkins automatically detects changes (within 2 minutes)
4. Builds new Docker image
5. Deploys updated container
6. Website live with changes at http://localhost:8081

## Verification
- Jenkins build shows "Started by an SCM change"
- Portfolio container running on port 8081
- Website accessible and updated with latest changes

---
*This project demonstrates professional DevOps practices and automated deployment workflows.*