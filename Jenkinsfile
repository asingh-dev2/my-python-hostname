pipeline {
    agent any

    environment {
        IMAGE = "ankitkumarhub/my-python-hostname"
        TAG = "${BUILD_NUMBER}"
        PATH = "/opt/homebrew/bin:${env.PATH}"
    }

    stages {

        stage('SonarCloud Scan') {
            steps {
                script {
                    def scannerHome = tool 'sonar-scanner'
                    withCredentials([string(credentialsId: 'sonar-token', variable: 'SONAR_TOKEN')]) {
                        sh """
                        ${scannerHome}/bin/sonar-scanner \
                          -Dsonar.projectKey=my-python-hostname \
                          -Dsonar.organization=asingh-dev2 \
                          -Dsonar.sources=. \
                          -Dsonar.host.url=https://sonarcloud.io \
                          -Dsonar.token=\$SONAR_TOKEN
                        """
                    }
                }
            }
        }


        stage('Build Image') {
            steps {
                sh """
                docker buildx create --use || true
                docker buildx build \
                  --platform linux/amd64 \
                  -t $IMAGE:$TAG \
                  -t $IMAGE:latest \
                  --load .
                """
            }
        }

        stage('Image Scan (Trivy)') {
            steps {
                sh '''
                trivy image \
                  --severity CRITICAL \
                  --ignore-unfixed \
                  --exit-code 1 \
                  $IMAGE:$TAG
                '''
            }
        }

        stage('Push Image') {
            steps {
                sh """
                docker push $IMAGE:$TAG
                docker push $IMAGE:latest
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
                curl -X POST -H 'Content-type: application/json' \
                --data '{"text":"Build SUCCESS: '"\$JOB_NAME"' - #'"\$BUILD_NUMBER"'"}' \
                "$SLACK_URL"
                """
            }
        }

        failure {
            withCredentials([string(credentialsId: 'slack-webhook', variable: 'SLACK_URL')]) {
                sh """
                curl -X POST -H 'Content-type: application/json' \
                --data '{"text":"Build FAILED: '"\$JOB_NAME"' - #'"\$BUILD_NUMBER"'"}' \
                "$SLACK_URL"
                """
            }
        }
    }
}
