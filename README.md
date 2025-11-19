# DevOps Learning with FastAPI

## 📚 Course Overview
Learn Docker, Kubernetes, and CI/CD pipelines by building and deploying a simple FastAPI application. This hands-on course covers the complete DevOps workflow from development to production.

## 🎯 Learning Objectives
By the end of this course, you will:
- Build a containerized FastAPI application
- Write and run automated tests
- Create Docker images and optimize them
- Deploy to Kubernetes (Minikube)
- Set up CI/CD pipelines with GitHub Actions
- Implement automated testing in CI
- Manage secrets and configurations
- Monitor and debug containerized applications
- Use Helm for Kubernetes deployments
- Implement rolling updates and rollbacks

## 📋 Prerequisites
- Python 3.10+ (3.11+ recommended)
- **uv** for package management
- Docker Desktop installed
- Minikube installed ✅
- kubectl installed
- Git and GitHub account
- Basic Python and API knowledge

### Check Your Setup
```bash
# Verify installations
python --version        # Python 3.10+
uv --version           # uv package manager
docker --version       # Docker 20.10+
minikube version       # Minikube 1.30+
kubectl version        # kubectl 1.27+
git --version          # Git 2.30+
```

## 📖 Course Structure

### Module 1: FastAPI Application
- **Lesson 1.1**: Simple FastAPI Hello World
- **Lesson 1.2**: Adding API Endpoints
- **Lesson 1.3**: Writing Unit Tests
- **Lesson 1.4**: Integration Tests
- **Lesson 1.5**: Test Coverage

### Module 2: Docker Basics
- **Lesson 2.1**: What is Docker?
- **Lesson 2.2**: Creating Dockerfile
- **Lesson 2.3**: Building Docker Images
- **Lesson 2.4**: Running Containers
- **Lesson 2.5**: Docker Compose
- **Lesson 2.6**: Multi-stage Builds
- **Lesson 2.7**: Image Optimization

### Module 3: Kubernetes with Minikube
- **Lesson 3.1**: What is Kubernetes?
- **Lesson 3.2**: Starting Minikube
- **Lesson 3.3**: Kubernetes Deployments
- **Lesson 3.4**: Services and Networking
- **Lesson 3.5**: ConfigMaps and Secrets
- **Lesson 3.6**: Health Checks
- **Lesson 3.7**: Scaling Applications

### Module 4: CI/CD with GitHub Actions
- **Lesson 4.1**: What is CI/CD?
- **Lesson 4.2**: GitHub Actions Basics
- **Lesson 4.3**: Automated Testing Pipeline
- **Lesson 4.4**: Docker Build Pipeline
- **Lesson 4.5**: Deployment Pipeline
- **Lesson 4.6**: Environment Variables & Secrets

### Module 5: Advanced Topics
- **Lesson 5.1**: Helm Charts
- **Lesson 5.2**: Rolling Updates
- **Lesson 5.3**: Rollback Strategies
- **Lesson 5.4**: Monitoring with Prometheus
- **Lesson 5.5**: Logging with ELK Stack
- **Lesson 5.6**: Production Best Practices

## 🚀 Quick Start (5 minutes)

### Step 1: Clone/Navigate to Project
```bash
cd c:\Users\jonathbenjamin_a\Learn\devops-learning
```

### Step 2: Install Dependencies with uv
```bash
# Create virtual environment
uv venv
.venv\Scripts\activate

# Install project
uv pip install -e ".[dev]"
```

### Step 3: Run the Application
```bash
python app/main.py
```

Visit: http://localhost:8000

### Step 4: Run Tests
```bash
pytest -v
```

### Step 5: Build Docker Image
```bash
docker build -t fastapi-hello:v1 .
```

### Step 6: Run in Docker
```bash
docker run -p 8000:8000 fastapi-hello:v1
```

### Step 7: Deploy to Minikube
```bash
# Start Minikube
minikube start

# Deploy application
kubectl apply -f k8s/

# Access service
minikube service fastapi-hello
```

## 📂 Project Structure
```
devops-learning/
├── README.md
├── GETTING-STARTED.md
├── pyproject.toml
├── .python-version
├── requirements.txt
├── Dockerfile                 # Multi-stage Docker build
├── Dockerfile.dev             # Development Docker image
├── docker-compose.yml         # Local development setup
├── .dockerignore
├── .gitignore
│
├── app/
│   ├── __init__.py
│   ├── main.py               # FastAPI application
│   ├── api/
│   │   ├── __init__.py
│   │   ├── health.py         # Health check endpoints
│   │   └── hello.py          # Hello world endpoints
│   ├── config.py             # Configuration management
│   └── models.py             # Pydantic models
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py           # Pytest fixtures
│   ├── test_main.py          # Main tests
│   ├── test_hello.py         # Hello endpoint tests
│   └── test_health.py        # Health check tests
│
├── k8s/                       # Kubernetes manifests
│   ├── deployment.yaml       # Deployment config
│   ├── service.yaml          # Service config
│   ├── configmap.yaml        # ConfigMap
│   ├── secret.yaml           # Secrets
│   ├── ingress.yaml          # Ingress rules
│   └── hpa.yaml              # Horizontal Pod Autoscaler
│
├── helm/                      # Helm charts
│   └── fastapi-hello/
│       ├── Chart.yaml
│       ├── values.yaml
│       └── templates/
│
├── .github/
│   └── workflows/
│       ├── ci.yml            # Continuous Integration
│       ├── cd.yml            # Continuous Deployment
│       └── test.yml          # Test automation
│
├── scripts/
│   ├── build.sh              # Build script
│   ├── deploy.sh             # Deploy script
│   └── test.sh               # Test script
│
└── lessons/
    ├── module-1/
    ├── module-2/
    ├── module-3/
    ├── module-4/
    └── module-5/
```

## 🎓 What You'll Build

### 1. FastAPI Application
```python
from fastapi import FastAPI

app = FastAPI(title="Hello DevOps")

@app.get("/")
def read_root():
    return {"message": "Hello, DevOps World!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
```

### 2. Dockerfile (Multi-stage)
```dockerfile
# Stage 1: Build
FROM python:3.11-slim as builder
WORKDIR /app
COPY pyproject.toml .
RUN pip install uv && uv pip install --system .

# Stage 2: Runtime
FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY app/ ./app/
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 3. Kubernetes Deployment
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: fastapi-hello
spec:
  replicas: 3
  selector:
    matchLabels:
      app: fastapi-hello
  template:
    spec:
      containers:
      - name: fastapi
        image: fastapi-hello:v1
        ports:
        - containerPort: 8000
```

### 4. GitHub Actions CI/CD
```yaml
name: CI/CD Pipeline
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Run tests
        run: pytest -v
      - name: Build Docker image
        run: docker build -t app:${{ github.sha }} .
```

## 🌟 Key Features

### ✅ Production-Ready Setup
- Multi-stage Docker builds (smaller images)
- Health checks and readiness probes
- Graceful shutdown handling
- Structured logging
- Configuration management

### ✅ Testing
- Unit tests with pytest
- Integration tests
- API tests
- Test coverage reporting
- Automated testing in CI

### ✅ Docker Optimization
- Multi-stage builds: 1GB → 150MB
- Layer caching
- .dockerignore for faster builds
- Security scanning

### ✅ Kubernetes Features
- Deployments with replicas
- Services (ClusterIP, NodePort, LoadBalancer)
- ConfigMaps for configuration
- Secrets for sensitive data
- Horizontal Pod Autoscaling
- Rolling updates with zero downtime

### ✅ CI/CD Pipeline
- Automated testing on every commit
- Docker image building
- Image tagging with Git SHA
- Automated deployment
- Environment-specific configs

## 📊 Learning Progress

### Beginner Path (Week 1-2)
- ✅ Build FastAPI app
- ✅ Write tests
- ✅ Create Dockerfile
- ✅ Run in Docker
- ✅ Deploy to Minikube

### Intermediate Path (Week 3-4)
- ✅ Set up GitHub Actions
- ✅ Automated testing
- ✅ CI/CD pipeline
- ✅ ConfigMaps and Secrets
- ✅ Scaling and load balancing

### Advanced Path (Week 5+)
- ✅ Helm charts
- ✅ Monitoring setup
- ✅ Logging aggregation
- ✅ Production deployment
- ✅ Security hardening

## 🔧 Tools & Technologies

| Category | Tools |
|----------|-------|
| **Language** | Python 3.11 |
| **Framework** | FastAPI |
| **Package Manager** | uv |
| **Testing** | pytest, pytest-cov |
| **Containerization** | Docker, Docker Compose |
| **Orchestration** | Kubernetes (Minikube) |
| **CI/CD** | GitHub Actions |
| **Package Management** | Helm |
| **Monitoring** | Prometheus, Grafana |
| **Logging** | ELK Stack |

## 💡 Real-World Skills

After this course, you'll know how to:
- ✅ Containerize any Python application
- ✅ Write production-ready Dockerfiles
- ✅ Deploy to Kubernetes clusters
- ✅ Set up automated CI/CD pipelines
- ✅ Implement automated testing
- ✅ Manage secrets securely
- ✅ Scale applications automatically
- ✅ Monitor application health
- ✅ Debug containerized apps
- ✅ Implement zero-downtime deployments

## 🎯 DevOps Workflow

```
┌─────────────────────────────────────────────────────────────┐
│                    Developer Workflow                       │
└─────────────────────────────────────────────────────────────┘
                            │
                            ↓
                    1. Write Code
                    2. Write Tests
                    3. Git Commit
                            │
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                    GitHub Actions (CI)                      │
│  • Checkout code                                            │
│  • Install dependencies                                     │
│  • Run tests (pytest)                                       │
│  • Check code quality (ruff, black)                         │
│  • Build Docker image                                       │
│  • Security scan                                            │
└─────────────────────────────────────────────────────────────┘
                            │
                            ↓ (if tests pass)
┌─────────────────────────────────────────────────────────────┐
│                    GitHub Actions (CD)                      │
│  • Tag Docker image                                         │
│  • Push to registry                                         │
│  • Update K8s manifests                                     │
│  • Deploy to Kubernetes                                     │
│  • Run smoke tests                                          │
└─────────────────────────────────────────────────────────────┘
                            │
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                    Kubernetes Cluster                       │
│  • Rolling update                                           │
│  • Health checks                                            │
│  • Auto-scaling                                             │
│  • Load balancing                                           │
│  • Monitoring                                               │
└─────────────────────────────────────────────────────────────┘
```

## 🌐 Industry Standards

This project follows:
- **12-Factor App** principles
- **GitOps** workflows
- **Infrastructure as Code** (IaC)
- **Container best practices**
- **Kubernetes patterns**
- **Security best practices**

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Docker Documentation](https://docs.docker.com/)
- [Kubernetes Documentation](https://kubernetes.io/docs/)
- [GitHub Actions](https://docs.github.com/en/actions)
- [12-Factor App](https://12factor.net/)
- [Minikube Tutorial](https://minikube.sigs.k8s.io/docs/start/)

## 🤝 Contributing

This is a learning project! Feel free to:
- Add more examples
- Improve documentation
- Report issues
- Suggest improvements

## 📄 License

MIT License - Use this for learning!

---

**Ready to become a DevOps engineer?** Start with `GETTING-STARTED.md`! 🚀

**Next Steps:**
1. Read `GETTING-STARTED.md` for setup
2. Complete Module 1 - Build the FastAPI app
3. Complete Module 2 - Containerize with Docker
4. Complete Module 3 - Deploy to Kubernetes
5. Complete Module 4 - Set up CI/CD
