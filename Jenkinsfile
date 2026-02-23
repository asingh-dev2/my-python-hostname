        stage('Deploy to Kubernetes') {
            steps {
                withCredentials([file(credentialsId: 'k8s', variable: 'KUBECONFIG')]) {
                    sh """
                    set -euo pipefail

                    NAMESPACE=default

                    echo "Checking cluster connectivity..."
                    kubectl get nodes

                    echo "Ensuring namespace exists..."
                    kubectl get namespace $NAMESPACE >/dev/null 2>&1 || kubectl create namespace $NAMESPACE

                    echo "Updating deployment image..."
                    kubectl -n $NAMESPACE set image deployment/hostname-app \
                    hostname-container=$IMAGE:$TAG

                    echo "Applying Kubernetes manifests..."
                    kubectl -n $NAMESPACE apply -f configmap.yaml
                    kubectl -n $NAMESPACE apply -f service.yaml
                    kubectl -n $NAMESPACE apply -f ingress.yaml

                    echo "Waiting for rollout to complete..."
                    kubectl -n $NAMESPACE rollout status deployment/hostname-app --timeout=180s

                    echo "Deployment completed successfully."
                    """
                }
            }
        }
