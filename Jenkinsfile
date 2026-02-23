pipeline {
    agent any

    environment {
        IMAGE = "ankitkumarhub/my-python-hostname"
        TAG   = "${BUILD_NUMBER}"
    }

    stages {

        stage('SonarCloud Scan') {
            steps {
                withCredentials([string(credentialsId: 'sonar-token', variable: 'SONAR_TOKEN')]) {
                    sh """
                    sonar-scanner \
                      -Dsonar.projectKey=my-python-hostname \
                      -Dsonar.organization=asingh-dev2 \
                      -Dsonar.sources=. \
                      -Dsonar.host.url=https://sonarcloud.io \
                      -Dsonar.token=\$SONAR_TOKEN
                    """
                }
            }
        }

        stage('Build & Push Docker Image') {
            steps {
                sh """
                set -e
                docker build -t $IMAGE:$TAG -t $IMAGE:latest .
                docker push $IMAGE:$TAG
                docker push $IMAGE:latest
                """
            }
        }

        stage('Security Scan (Trivy)') {
            steps {
                sh """
                trivy image --severity CRITICAL --ignore-unfixed --exit-code 1 $IMAGE:$TAG
                """
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                withCredentials([file(credentialsId: 'k8s', variable: 'KUBECONFIG')]) {
                    sh """
                    set -e
                    kubectl apply -f configmap.yaml
                    kubectl apply -f service.yaml
                    kubectl apply -f ingress.yaml
                    kubectl set image deployment/hostname-app hostname-container=$IMAGE:$TAG
                    kubectl rollout status deployment/hostname-app --timeout=120s
                    """
                }
            }
        }
    }

    post {
        always {
            withCredentials([string(credentialsId: 'slack-webhook', variable: 'SLACK_URL')]) {
                sh """
                STATUS=${currentBuild.currentResult}
                curl -X POST -H 'Content-type: application/json' \
                --data "{\"text\":\"Build ${STATUS}: ${JOB_NAME} - #${BUILD_NUMBER}\"}" \
                $SLACK_URL
                """
            }
        }
    }
}
