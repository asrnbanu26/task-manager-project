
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
                bat 'python --version'
                bat 'python -m py_compile app.py'
            }
        }

        stage('Docker Build') {
            steps {
                bat 'docker build -t task-manager:jenkins .'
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
