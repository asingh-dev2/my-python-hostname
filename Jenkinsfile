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

        stage('SonarCloud Scan') {
            steps {
                script {
                    withCredentials([string(credentialsId: 'sonar-token', variable: 'SONAR_TOKEN')]) {
                        sh """
                        sonar-scanner \
                          -Dsonar.projectKey=my-python-hostname \
                          -Dsonar.organization=asingh-dev2 \
                          -Dsonar.sources=. \
                          -Dsonar.host.url=https://sonarcloud.io \
                          -Dsonar.token=$SONAR_TOKEN
                        """
                    }
                }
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
                withCredentials([file(credentialsId: 'k8s', variable: 'KUBECONFIG')]) {
                    sh """
                    kubectl get nodes
                    kubectl set image deployment/hostname-app \
                    hostname-container=$IMAGE:$TAG
                    """
                }
            }
        }
    }
    post {
        success {
            withCredentials([string(credentialsId: 'slack-webhook', variable: 'SLACK_URL')]) {
                sh """
                curl -X POST -H 'Content-type: application/json' \\
                --data '{"text":" Build SUCCESS: ${JOB_NAME} - #${BUILD_NUMBER}"}' \\
                $SLACK_URL
                """
            }
        }

        failure {
            withCredentials([string(credentialsId: 'slack-webhook', variable: 'SLACK_URL')]) {
                sh """
                curl -X POST -H 'Content-type: application/json' \\
                --data '{"text":" Build FAILED: ${JOB_NAME} - #${BUILD_NUMBER}"}' \\
                $SLACK_URL
                """
            }
        }
    }
}
