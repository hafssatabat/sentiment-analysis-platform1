pipeline {
    agent any
    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }
        stage('Build') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/python -m pip install -r requirements.txt
                    .venv/bin/python -m compileall -q api src
                    mkdir -p dist
                    tar --exclude=__pycache__ -czf dist/sentiment-api.tar.gz api src requirements.txt
                '''
            }
        }
        stage('Test') {
            steps {
                sh '.venv/bin/python -m pytest tests -v'
            }
        }
    }
    post {
        success {
            archiveArtifacts artifacts: 'dist/*.tar.gz', fingerprint: true
        }
    }
}
