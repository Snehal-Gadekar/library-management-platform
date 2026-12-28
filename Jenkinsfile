pipeline {
    agent { label 'local-wsl' }

    options {
        skipDefaultCheckout()
        disableConcurrentBuilds()
        timestamps()
        buildDiscarder(logRotator(numToKeepStr: '10'))
        timeout(time: 30, unit: 'MINUTES')
    }

    environment {
        IMAGE_NAME = 'library-platform'
        IMAGE_TAG = "v1.${BUILD_NUMBER}"
        KUBE_CONTEXT = 'minikube'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Environment Verification') {
            steps {
                sh '''
                    whoami
                    hostname
                    python3 --version
                    docker --version
                    docker info > /dev/null
                    minikube status
                    kubectl --context="$KUBE_CONTEXT" get nodes
                '''
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/python -m pip install -r requirements.txt
                '''
            }
        }

        stage('Code Quality Check') {
            steps {
                sh '''
                    .venv/bin/python -m flake8 app database tests run.py --select=E9,F63,F7,F82
                '''
            }
        }

        stage('Automated Testing') {
            steps {
                sh '''
                    mkdir -p reports

                    .venv/bin/python -m pytest tests/ -v \
                        --cov=app \
                        --cov=database \
                        --cov-report=term-missing \
                        --cov-report=xml:reports/coverage.xml \
                        --cov-report=html:reports/coverage \
                        --junitxml=reports/junit.xml
                '''
            }
        }

        stage('Docker Image Build') {
            steps {
                sh '''
                    docker build -t "$IMAGE_NAME:$IMAGE_TAG" .
                    docker images "$IMAGE_NAME"
                '''
            }
        }

        stage('Docker Health Verification') {
            steps {
                sh '''
                    CONTAINER="library-ci-${BUILD_NUMBER}"

                    trap 'docker rm -f "$CONTAINER" >/dev/null 2>&1 || true' EXIT

                    docker run -d \
                        --name "$CONTAINER" \
                        -p 127.0.0.1::5000 \
                        "$IMAGE_NAME:$IMAGE_TAG"

                    PORT=$(docker port "$CONTAINER" 5000/tcp | cut -d: -f2)

                    for attempt in $(seq 1 30); do
                        if curl -fsS "http://127.0.0.1:$PORT/api/health" > reports/docker-health.json; then
                            cat reports/docker-health.json
                            exit 0
                        fi
                        sleep 2
                    done

                    docker logs "$CONTAINER"
                    exit 1
                '''
            }
        }

        stage('Load Image into Minikube') {
            steps {
                sh '''
                    minikube -p minikube image load "$IMAGE_NAME:$IMAGE_TAG"
                '''
            }
        }

        stage('Kubernetes Deployment') {
            steps {
                sh '''
                    kubectl --context="$KUBE_CONTEXT" \
                        set image --local \
                        -f k8s/deployment.yaml \
                        library-container="$IMAGE_NAME:$IMAGE_TAG" \
                        -o yaml > reports/deployment-rendered.yaml

                    kubectl --context="$KUBE_CONTEXT" apply \
                        -f reports/deployment-rendered.yaml

                    kubectl --context="$KUBE_CONTEXT" apply \
                        -f k8s/service.yaml
                '''
            }
        }

        stage('Rollout Verification') {
            steps {
                sh '''
                    kubectl --context="$KUBE_CONTEXT" rollout status \
                        deployment/library-deployment --timeout=300s

                    kubectl --context="$KUBE_CONTEXT" get deployments
                    kubectl --context="$KUBE_CONTEXT" get pods -o wide
                    kubectl --context="$KUBE_CONTEXT" get services

                    kubectl --context="$KUBE_CONTEXT" get deployment \
                        library-deployment -o yaml > reports/deployment-status.yaml
                '''
            }
        }

        stage('Final Application Health Check') {
            steps {
                sh '''
                    SERVICE_URL="http://$(minikube -p minikube ip):30080"

                    curl -fsS \
                        --retry 10 \
                        --retry-delay 3 \
                        --max-time 10 \
                        "$SERVICE_URL/api/health" \
                        > reports/kubernetes-health.json

                    cat reports/kubernetes-health.json

                    .venv/bin/python -c 'import json; assert json.load(open("reports/kubernetes-health.json"))["status"] == "UP"'

                    echo "Kubernetes application is healthy."
                '''
            }
        }
    }

    post {
        always {
            junit testResults: 'reports/junit.xml', allowEmptyResults: true
            archiveArtifacts artifacts: 'reports/**/*', allowEmptyArchive: true
        }

        success {
            echo 'Library Management CI/CD Pipeline Successful!'
        }

        failure {
            echo 'CI/CD Pipeline Failed. Check Console Output.'
        }

        cleanup {
            cleanWs()
        }
    }
}
