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

        stage('SonarQube Scan') {
            steps {
                script {
                    def scannerHome = tool 'sonar-scanner'
                    withSonarQubeEnv('SonarQube Scanner') {
                        sh "${scannerHome}/bin/sonar-scanner"
                    }
                }
            }
        }

        stage('Quality Gate') {
            steps {
                timeout(time: 2, unit: 'MINUTES') {
                    waitForQualityGate abortPipeline: true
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
