
pipeline {
    agent any

    environment {
        IMAGE = 'fastapi'
        KUBE_CONTEXT = 'docker-desktop'
    }

    stages {

        stage('Checkout') {
    steps {
        checkout scm
    }
  }
        stage('Check Environment') {
            steps {
                powershell '''
                    docker info
                    if ($LASTEXITCODE -ne 0) {
                        throw "Docker is not running"
                    }

                    kubectl config use-context $env:KUBE_CONTEXT
                    kubectl get nodes
                    if ($LASTEXITCODE -ne 0) {
                        throw "Kubernetes is not ready"
                    }
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                powershell '''
                    docker build -t "$env:IMAGE`:$env:BUILD_NUMBER" .

                    if ($LASTEXITCODE -ne 0) {
                        throw "Docker build failed"
                    }
                '''
            }
        }

stage('Deploy to Kubernetes') {
    steps {
        powershell '''
            $image = "$env:IMAGE`:$env:BUILD_NUMBER"

            $yaml = Get-Content "k8s/deployment.yaml" -Raw

            $yaml = $yaml.Replace("__IMAGE__", $image)

            $manifestPath = Join-Path `
                $env:WORKSPACE `
                "deployment-rendered.yaml"

            [System.IO.File]::WriteAllText(
                $manifestPath,
                $yaml,
                (New-Object System.Text.UTF8Encoding($false))
            )

            kubectl apply -f $manifestPath

            if ($LASTEXITCODE -ne 0) {
                throw "Deployment failed"
            }

            kubectl apply -f k8s/service.yaml

            if ($LASTEXITCODE -ne 0) {
                throw "Service creation failed"
            }
        '''
    }
}

        stage('Verify Deployment') {
            steps {
                powershell '''
                    kubectl rollout status deployment/fastapi-deployment --timeout=180s

                    if ($LASTEXITCODE -ne 0) {
                        throw "Deployment rollout failed"
                    }

                    kubectl get pods
                    kubectl get services
                '''
            }
        }
    }

    post {
        success {
            echo 'Application deployed successfully!'
            echo 'URL: http://localhost:8000'
        }

        failure {
            echo 'Pipeline failed. Check Console Output.'
        }
    }
}
