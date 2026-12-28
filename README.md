# Enterprise Smart Library Management Platform

## Project Overview

A Flask-based library management platform developed using
DevOps practices, automated testing, containerization,
Kubernetes orchestration and continuous integration
and continuous deployment (CI/CD).

## Project Features

- Student and faculty registration
- Book management and searching
- Book borrowing and returning
- Automatic inventory updates
- Borrowing limit validation
- REST API endpoints
- Interactive web dashboard
- Automated testing and code coverage
- Automated Docker image creation
- Kubernetes rolling deployments
- Application health monitoring

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Flask | Web framework and REST APIs |
| HTML, CSS, JavaScript | Web dashboard |
| Git and GitHub | Version control |
| Pytest | Automated testing |
| Flake8 | Code quality checks |
| Jenkins | CI/CD automation |
| Docker | Containerization |
| Gunicorn | Application server |
| Kubernetes | Container orchestration |
| Minikube | Local Kubernetes cluster |
| AWS EC2 | Jenkins controller hosting |
| Ubuntu WSL2 | Jenkins agent and deployment environment |

## Deployment Architecture

The project uses a hybrid deployment architecture.

- Jenkins controller runs on AWS EC2.
- Jenkins agent runs on local Ubuntu WSL2.
- The agent connects through a secure SSH tunnel
  using Jenkins WebSocket communication.
- Docker builds application images on the local agent.
- Minikube hosts the Kubernetes application.
- Kubernetes maintains three application replicas.

Local Kubernetes was selected because the available
EC2 instance had insufficient memory for Minikube.

## CI/CD Pipeline

1. Checkout source code from GitHub.
2. Verify the execution environment.
3. Install Python dependencies.
4. Perform code quality checks.
5. Execute automated tests and generate coverage reports.
6. Build a versioned Docker image.
7. Verify Docker application health.
8. Load the Docker image into Minikube.
9. Deploy the application to Kubernetes.
10. Verify the rolling deployment.
11. Perform the final application health check.
12. Archive reports and clean the Jenkins workspace.

Jenkins SCM polling is configured to check the main
branch approximately every five minutes.

## Project Structure

```text
library-management-platform/
├── app/
│   ├── models/
│   ├── routes/
│   ├── services/
│   └── templates/
├── database/
├── tests/
├── k8s/
│   ├── deployment.yaml
│   └── service.yaml
├── Dockerfile
├── .dockerignore
├── Jenkinsfile
├── requirements.txt
├── run.py
├── .gitignore
└── README.md
```

## Local Application Setup

```bash
git clone https://github.com/Snehal-Gadekar/library-management-platform.git
cd library-management-platform
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

Application URL: http://localhost:5000

## Automated Testing

```bash
python -m pytest tests/ -v --cov=app --cov=database
```

Verified results from Jenkins Build #12:

- Total tests: 24
- Passed tests: 24
- Failed tests: 0
- Code coverage: 92%

## Docker Deployment

```bash
docker build -t library-platform:v1.0.0 .
docker run -d --name library-container \
  -p 127.0.0.1:5000:5000 library-platform:v1.0.0
```

Health endpoint: http://localhost:5000/api/health

Stop the standalone container before Kubernetes testing
if it is no longer required.

```bash
docker stop library-container
docker rm library-container
```

## Kubernetes Deployment

```bash
minikube start --driver=docker
minikube image load library-platform:v1.0.0
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl rollout status deployment/library-deployment
kubectl get deployments
kubectl get pods
kubectl get services
```

Kubernetes configuration:

- Application replicas: 3
- Container port: 5000
- Service type: NodePort
- NodePort: 30080
- Liveness and readiness health probes
- Rolling update deployment strategy

The Jenkins pipeline automatically deploys versioned
Docker images using the Jenkins build number.

## Access the Kubernetes Dashboard

```bash
kubectl port-forward service/library-service 5002:5000
```

Keep the port-forwarding terminal running.

Application URL: http://localhost:5002

Health endpoint: http://localhost:5002/api/health

## Verified Implementation Results

| Component | Result |
|---|---|
| Jenkins main branch build | Build #12 - SUCCESS |
| Automated tests | 24 passed |
| Code coverage | 92% |
| Docker image | library-platform:v1.12 |
| Kubernetes replicas | 3/3 Ready |
| Application health | UP |
| SCM polling | Verified on main branch |
| Web dashboard | Working |

## Database and Limitations

The application uses an in-memory database implemented
with Python data structures.

- Application data resets when the process restarts.
- Data is not shared between Kubernetes replicas.
- Use a single pod connection for consistent borrowing
  and returning demonstrations.
- The Kubernetes application is locally hosted.
- Persistent shared storage would be required for
  a production deployment.

## Project Status

All seven implementation phases are completed.

The main branch CI/CD pipeline, Docker deployment,
Kubernetes rollout and application health have been
successfully verified.

Automatic SCM-triggered deployment verification is pending.

## Developer

Snehal Gadekar
