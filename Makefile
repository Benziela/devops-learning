.PHONY: help install dev clean test docker-build docker-run k8s-deploy k8s-delete

help:
	@echo "DevOps Learning Project Commands"
	@echo "================================="
	@echo "install          - Install dependencies with uv"
	@echo "dev              - Install with dev dependencies"
	@echo "clean            - Remove virtual environment and cache"
	@echo "run              - Run application locally"
	@echo "test             - Run tests"
	@echo "test-cov         - Run tests with coverage"
	@echo "docker-build     - Build Docker image"
	@echo "docker-run       - Run Docker container"
	@echo "docker-stop      - Stop Docker container"
	@echo "docker-compose   - Run with Docker Compose"
	@echo "k8s-deploy       - Deploy to Kubernetes"
	@echo "k8s-delete       - Delete from Kubernetes"
	@echo "k8s-status       - Check Kubernetes status"
	@echo "minikube-start   - Start Minikube"
	@echo "minikube-stop    - Stop Minikube"

install:
	uv venv
	uv pip install -e .

dev:
	uv venv
	uv pip install -e ".[dev]"

clean:
	rm -rf .venv __pycache__ .pytest_cache .ruff_cache .coverage htmlcov
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

run:
	python app/main.py

test:
	pytest -v

test-cov:
	pytest -v --cov=app --cov-report=html --cov-report=term

docker-build:
	docker build -t fastapi-hello:v1 .

docker-run:
	docker run -d -p 8000:8000 --name fastapi-hello fastapi-hello:v1

docker-stop:
	docker stop fastapi-hello || true
	docker rm fastapi-hello || true

docker-compose:
	docker-compose up -d

docker-compose-down:
	docker-compose down

k8s-deploy:
	kubectl apply -f k8s/

k8s-delete:
	kubectl delete -f k8s/

k8s-status:
	kubectl get all -l app=fastapi-hello

minikube-start:
	minikube start

minikube-stop:
	minikube stop

minikube-service:
	minikube service fastapi-hello
