pipeline {
    agent any

    environment {
        IMAGE = "ankitdockerhub/my-python-hostname"
        TAG = "${BUILD_NUMBER}"
    }

    stages {

        stage('Clone') {
            steps {
                git branch: 'main',
                url: 'git@github.com:asingh-dev2/my-python-hostname.git'
            }
        }

        stage('Build') {
            steps {
                sh "docker build -t $IMAGE:$TAG ."
            }
        }

        stage('Push') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'USER',
                    passwordVariable: 'PASS'
                )]) {
                    sh "docker login -u $USER -p $PASS"
                    sh "docker push $IMAGE:$TAG"
                }
            }
        }

        stage('Deploy') {
            steps {
                sh """
                kubectl set image deployment/hostname-app \
                hostname-container=$IMAGE:$TAG
                """
            }
        }
    }
}