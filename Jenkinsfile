pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Starting Task Manager CI pipeline'
                checkout scm
            }
        }

        stage('Python Validation') {
            steps {
                bat '"C:\\Users\\Asrin banu\\AppData\\Local\\Programs\\Python\\Python313\\python.exe" --version'
                bat '"C:\\Users\\Asrin banu\\AppData\\Local\\Programs\\Python\\Python313\\python.exe" -m py_compile app.py'
            }
        }

        stage('Docker Build') {
            steps {
                bat '"C:\\Users\\Asrin banu\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" build -t task-manager:jenkins .'
            }
        }
    }

    post {
        success {
            echo 'Task Manager pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check the console output.'
        }
    }
}