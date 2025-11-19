# Getting Started with DevOps Learning

## 🚀 Quick Start (10 minutes)

### Step 1: Verify Prerequisites
```bash
# Check all tools are installed
python --version        # Should be 3.10+
uv --version           # uv package manager
docker --version       # Docker Desktop
minikube version       # Minikube
kubectl version        # kubectl
git --version          # Git
```

If any are missing, install them first!

### Step 2: Clone/Navigate to Project
```bash
cd c:\Users\jonathbenjamin_a\Learn\devops-learning
```

### Step 3: Install Dependencies with uv
```bash
# Install uv if not installed
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Create virtual environment and install
uv venv
.venv\Scripts\activate
uv pip install -e ".[dev]"
```

### Step 4: Run the Application Locally
```bash
python app\main.py
```

**Expected output:**
```
🚀 Starting FastAPI Hello World API
====================================
📍 API: http://localhost:8000
📚 Docs: http://localhost:8000/docs
====================================
```

**Test it:**
- Visit: http://localhost:8000
- Interactive docs: http://localhost:8000/docs
- Health check: http://localhost:8000/health

### Step 5: Run Tests
```bash
pytest -v
```

**Expected output:**
```
tests/test_main.py::test_read_root PASSED
tests/test_main.py::test_hello_with_name PASSED
tests/test_main.py::test_health_check PASSED
...
=============== 15 passed in 2.50s ===============
```

---

## 🐳 Docker Tutorial

### Build Docker Image
```bash
docker build -t fastapi-hello:v1 .
```

**This will:**
1. Use multi-stage build
2. Install dependencies with uv
3. Create minimal production image
4. Run as non-root user

**Expected output:**
```
[+] Building 45.2s (15/15) FINISHED
Successfully tagged fastapi-hello:v1
```

### Run Docker Container
```bash
docker run -d -p 8000:8000 --name my-api fastapi-hello:v1
```

**Explanation:**
- `-d`: Run in background (detached)
- `-p 8000:8000`: Map port 8000 (host:container)
- `--name my-api`: Name the container
- `fastapi-hello:v1`: Image to run

**Test it:**
```bash
curl http://localhost:8000
curl http://localhost:8000/health
```

### Docker Management Commands
```bash
# View running containers
docker ps

# View logs
docker logs my-api

# Follow logs (live)
docker logs -f my-api

# Stop container
docker stop my-api

# Remove container
docker rm my-api

# View images
docker images

# Remove image
docker rmi fastapi-hello:v1
```

### Docker Compose (Multi-container)
```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop all services
docker-compose down
```

---

## ☸️ Kubernetes Tutorial (Minikube)

### Step 1: Start Minikube
```bash
minikube start
```

**Expected output:**
```
😄  minikube v1.32.0 on Windows 11
✨  Using the docker driver
👍  Starting control plane node minikube
🚀  Launching Kubernetes v1.28.0
🏄  Done! kubectl is now configured to use "minikube"
```

### Step 2: Build Image in Minikube
```bash
# Use Minikube's Docker daemon
minikube docker-env
@FOR /f "tokens=*" %i IN ('minikube -p minikube docker-env --shell cmd') DO @%i

# Build image (now available in Minikube)
docker build -t fastapi-hello:v1 .
```

**Why?** Minikube uses its own Docker daemon. Building here makes the image available to Kubernetes.

### Step 3: Deploy to Kubernetes
```bash
# Apply all manifests
kubectl apply -f k8s/

# Watch deployment progress
kubectl get pods -w
```

**Expected output:**
```
deployment.apps/fastapi-hello created
service/fastapi-hello created
configmap/fastapi-hello-config created
```

### Step 4: Access the Application
```bash
# Get service URL
minikube service fastapi-hello

# Or get the URL
minikube service fastapi-hello --url
```

**This will:**
1. Open your browser
2. Navigate to the service
3. Show your application running in Kubernetes!

### Kubernetes Management Commands
```bash
# View deployments
kubectl get deployments

# View pods
kubectl get pods

# View services
kubectl get services

# View all resources
kubectl get all

# Describe a pod (detailed info)
kubectl describe pod <pod-name>

# View logs
kubectl logs <pod-name>

# Follow logs
kubectl logs -f <pod-name>

# Execute command in pod
kubectl exec -it <pod-name> -- /bin/sh

# Delete resources
kubectl delete -f k8s/
```

---

## 🔄 CI/CD Tutorial

### Set Up GitHub Repository

1. **Create GitHub Repository:**
```bash
git init
git add .
git commit -m "Initial commit: FastAPI DevOps learning project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/devops-learning.git
git push -u origin main
```

2. **GitHub Actions Workflows:**
   - `.github/workflows/ci.yml` - Runs on every push
   - `.github/workflows/cd.yml` - Deploys on merge to main

3. **What Happens Automatically:**
   - ✅ Run all tests
   - ✅ Check code quality (ruff, black)
   - ✅ Build Docker image
   - ✅ Security scan (Trivy)
   - ✅ Generate coverage report
   - ✅ Tag and push image (on main)

### View GitHub Actions
1. Go to your repo on GitHub
2. Click "Actions" tab
3. See workflows running!

---

## 📚 Complete Learning Path

### Week 1: Basics
1. ✅ Run app locally
2. ✅ Write and run tests
3. ✅ Understand FastAPI endpoints
4. ✅ Explore interactive docs

### Week 2: Docker
1. ✅ Build Docker image
2. ✅ Run container locally
3. ✅ Understand Dockerfile
4. ✅ Multi-stage builds
5. ✅ Docker Compose

### Week 3: Kubernetes
1. ✅ Start Minikube
2. ✅ Deploy application
3. ✅ Create service
4. ✅ Scale replicas
5. ✅ Update deployment
6. ✅ ConfigMaps & Secrets

### Week 4: CI/CD
1. ✅ Set up GitHub Actions
2. ✅ Automated testing
3. ✅ Docker build in CI
4. ✅ Automated deployment
5. ✅ Environment management

---

## 🎯 Practice Exercises

### Exercise 1: Modify the Application
1. Add a new endpoint in `app/main.py`
2. Write a test for it in `tests/test_main.py`
3. Run tests locally
4. Rebuild Docker image
5. Redeploy to Kubernetes

### Exercise 2: Scale the Application
```bash
# Scale to 5 replicas
kubectl scale deployment fastapi-hello --replicas=5

# Watch pods come online
kubectl get pods -w

# Verify
kubectl get deployments
```

### Exercise 3: Rolling Update
1. Modify application (change a message)
2. Rebuild image with new tag: `docker build -t fastapi-hello:v2 .`
3. Update deployment: `kubectl set image deployment/fastapi-hello fastapi=fastapi-hello:v2`
4. Watch rollout: `kubectl rollout status deployment/fastapi-hello`

### Exercise 4: Rollback
```bash
# View rollout history
kubectl rollout history deployment/fastapi-hello

# Rollback to previous version
kubectl rollout undo deployment/fastapi-hello

# Rollback to specific revision
kubectl rollout undo deployment/fastapi-hello --to-revision=1
```

---

## 🐛 Troubleshooting

### Tests Failing
```bash
# Make sure you're in virtual environment
.venv\Scripts\activate

# Reinstall dependencies
uv pip install -e ".[dev]"

# Run tests with verbose output
pytest -vv
```

### Docker Build Fails
```bash
# Clear Docker cache
docker builder prune

# Rebuild without cache
docker build --no-cache -t fastapi-hello:v1 .
```

### Minikube Issues
```bash
# Stop Minikube
minikube stop

# Delete and restart
minikube delete
minikube start

# Check status
minikube status

# View logs
minikube logs
```

### Kubernetes Deployment Issues
```bash
# Check pod status
kubectl get pods

# Describe pod for errors
kubectl describe pod <pod-name>

# View pod logs
kubectl logs <pod-name>

# Delete and reapply
kubectl delete -f k8s/
kubectl apply -f k8s/
```

### Port Already in Use
```bash
# Windows - Find process using port 8000
netstat -ano | findstr :8000

# Kill process
taskkill /PID <process_id> /F
```

---

## 📊 Verification Checklist

Before moving to next module, verify:

**Module 1 - FastAPI:**
- [ ] App runs locally
- [ ] All endpoints working
- [ ] Tests passing
- [ ] Coverage > 80%

**Module 2 - Docker:**
- [ ] Image builds successfully
- [ ] Container runs
- [ ] Health check works
- [ ] Image size < 200MB

**Module 3 - Kubernetes:**
- [ ] Minikube running
- [ ] Deployment successful
- [ ] All pods running
- [ ] Service accessible

**Module 4 - CI/CD:**
- [ ] GitHub Actions running
- [ ] Tests pass in CI
- [ ] Docker builds in CI
- [ ] No security vulnerabilities

---

## 🌟 Pro Tips

1. **Use Minikube Dashboard:**
```bash
minikube dashboard
```
Visual interface for managing Kubernetes!

2. **Quick Port Forward:**
```bash
kubectl port-forward svc/fastapi-hello 8000:80
```
Access service without NodePort.

3. **Watch Resources:**
```bash
kubectl get pods -w
```
Live updates on pod status.

4. **Logs from All Pods:**
```bash
kubectl logs -l app=fastapi-hello --all-containers=true -f
```

5. **Docker Image Size:**
```bash
docker images fastapi-hello:v1 --format "{{.Size}}"
```

---

## 📖 Next Steps

1. **Read lessons** in `lessons/` directory
2. **Complete exercises** above
3. **Modify and experiment** with code
4. **Deploy your own app** using this template
5. **Share your progress** on GitHub

---

## 🎓 What You've Learned

By now you should understand:
- ✅ FastAPI application structure
- ✅ Writing automated tests
- ✅ Building Docker images
- ✅ Running containers
- ✅ Kubernetes deployments
- ✅ Kubernetes services
- ✅ CI/CD with GitHub Actions
- ✅ Automated testing in pipelines
- ✅ Container orchestration
- ✅ Scaling applications

---

**Congratulations!** 🎉 You're on your way to becoming a DevOps engineer!

For detailed explanations, check the lessons in `lessons/` directory.
