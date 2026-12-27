pipeline {
    agent any

    options {
        skipDefaultCheckout()
        disableConcurrentBuilds()
        timestamps()
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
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
    }

    post {
        always {
            junit testResults: 'reports/junit.xml', allowEmptyResults: true
            archiveArtifacts artifacts: 'reports/**/*', allowEmptyArchive: true
        }

        success {
            echo 'Library Management CI Pipeline Successful!'
        }

        failure {
            echo 'CI Pipeline Failed. Check Console Output.'
        }

        cleanup {
            cleanWs()
        }
    }
}
