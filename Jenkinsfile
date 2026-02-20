pipeline {
    agent any

    environment {
        IMAGE = "ankitkumarhub/my-python-hostname"
        TAG = "${BUILD_NUMBER}"
    }

    stages {

        stage('Clone Code') {
            steps {
                git branch: 'main',
                url: 'git@github.com:asingh-dev2/my-python-hostname.git'
            }
        }

        stage('Build & Push (amd64)') {
            steps {
                sh """
                docker buildx create --use || true
                docker buildx build \
                  --platform linux/amd64 \
                  -t $IMAGE:$TAG \
                  -t $IMAGE:latest \
                  --push .
                """
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                sh """
                kubectl set image deployment/hostname-app \
                hostname-container=$IMAGE:$TAG
                """
            }
        }
    }
}