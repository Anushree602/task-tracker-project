# DevOps Task Tracker – Two-Tier Application Using Docker

## About the Project

I developed this project to get practical experience with Docker and application deployment.

The project is a simple Task Tracker application where users can add, view, edit, update the status, and delete tasks.

I used Python Flask for the application and MySQL to store the task details. I created separate Docker containers for Flask and MySQL and connected them using a custom Docker bridge network.

I also worked on deploying the application on an AWS EC2 Ubuntu instance.

## Technologies Used

- Python
- Flask
- HTML and CSS
- MySQL
- Docker
- Dockerfile
- Docker Bridge Network
- Docker Volume
- AWS EC2
- Ubuntu
- Git and GitHub

## Application Features

- Add new tasks.
- View all saved tasks.
- Edit task details.
- Change task status to Pending or Completed.
- Delete tasks.
- Store task information in MySQL.

## Project Architecture

I divided the application into two parts:

**1. Application Layer (Flask)**

The Flask application handles user requests and application logic. The frontend is created using HTML and CSS. When a user performs an operation, Flask processes the request and communicates with the database.

**2. Database Layer (MySQL)**

MySQL is used to store all task details, including task name, description, status, and creation date.

Both services run in separate Docker containers.

## How Docker Works in This Project

- Created a custom Dockerfile to build the Flask application image.
- Built the image using the Python base image.
- Started the Flask application in a container named `flask-app`.
- Started MySQL in a separate container named `mysql-db`.
- Created a custom Docker bridge network named `task-network`.
- Connected both containers to the same network.
- Used environment variables to configure the database connection.
- Used a Docker volume named `mysql-data` to keep database data persistent.

The Flask container connects to MySQL using the container name `mysql-db`, instead of using localhost.

## Project Structure

```text
devops-task-tracker/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── init.sql
│
├── templates/
│   ├── index.html
│   └── edit.html
│
└── static/
    └── style.css
```

## Steps I Followed

1. Created the Task Tracker application using Python Flask.
2. Created the frontend using HTML and CSS.
3. Connected the Flask application with MySQL.
4. Created a Dockerfile for the application.
5. Built a custom Docker image.
6. Created a Docker bridge network.
7. Started the MySQL container with database configuration.
8. Started the Flask container and connected it to MySQL.
9. Checked communication between both containers.
10. Tested the application through the browser.
11. Verified the task records inside the MySQL database.
12. Deployed the application on an AWS EC2 Ubuntu instance.

## Important Docker Commands

**Build Docker Image**

```bash
docker build -t devops-task-tracker:v1 .
```

**Create Docker Network**

```bash
docker network create task-network
```

**Check Running Containers**

```bash
docker ps
```

**Check Docker Images**

```bash
docker images
```

**Check Docker Network**

```bash
docker network inspect task-network
```

**Check Flask Logs**

```bash
docker logs flask-app
```

**Check MySQL Logs**

```bash
docker logs mysql-db
```

## Application Access

After starting both containers, I accessed the application using:

```text
http://YOUR_EC2_PUBLIC_IP:5000
```

## Testing

I tested the application by performing the following operations:

- Added new tasks.
- Viewed the saved tasks.
- Edited existing tasks.
- Changed task status from Pending to Completed.
- Deleted tasks.
- Checked the records directly inside MySQL.
- Verified that database data remained available after restarting the MySQL container.

## What I Learned

While working on this project, I got practical experience with:

- Creating Docker images using a custom Dockerfile.
- Running applications inside Docker containers.
- Working with multiple containers.
- Creating Docker networks and connecting containers.
- Connecting a Flask application with a MySQL database.
- Using environment variables for database configuration.
- Using Docker volumes for data persistence.
- Deploying an application on AWS EC2.
- Checking container logs and troubleshooting issues.

## Conclusion

This project helped me understand how a frontend, backend, and database work together in a containerized application. I also got hands-on experience with Docker networking, image building, container management, and deploying an application on AWS EC2.

**Project Type:** Two-Tier Application

**Domain:** Cloud and DevOps

**Developed Using:** Python Flask, MySQL, Docker and AWS EC2
