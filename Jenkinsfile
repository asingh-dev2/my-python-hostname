pipeline {
    agent any

    environment {
        IMAGE = "ankitkumarhub/my-python-hostname"
        TAG   = "${BUILD_NUMBER}"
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

        // ✅ FIXED: Build for linux/amd64
        stage('Build & Push Docker Image') {
            steps {
                sh '''
                set -e
                docker buildx create --use || true
                docker buildx build \
                  --platform linux/amd64 \
                  -t $IMAGE:$TAG \
                  -t $IMAGE:latest \
                  --push .
                '''
            }
        }

        stage('Security Scan (Trivy)') {
            steps {
                sh '''
                set -e
                /opt/homebrew/bin/trivy image \
                --severity CRITICAL \
                --ignore-unfixed \
                --exit-code 1 \
                $IMAGE:$TAG
                '''
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                withCredentials([file(credentialsId: 'k8s', variable: 'KUBECONFIG')]) {
                    sh '''
                    set -e
                    kubectl apply -f configmap.yaml
                    kubectl apply -f service.yaml
                    kubectl apply -f ingress.yaml
                    kubectl set image deployment/hostname-app hostname-container=$IMAGE:$TAG
                    kubectl rollout status deployment/hostname-app --timeout=120s
                    '''
                }
            }
        }
    }

    post {
        always {
            withCredentials([string(credentialsId: 'slack-webhook', variable: 'SLACK_URL')]) {
                sh """
                curl -X POST -H "Content-type: application/json" \
                --data "{\\"text\\": \\"Build ${currentBuild.currentResult}: ${JOB_NAME} - #${BUILD_NUMBER}\\"}" \
                \$SLACK_URL
                """
            }
        }
    }
}