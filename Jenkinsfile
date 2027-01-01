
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

        stage('Docker Deploy') {
            steps {
                bat 'docker stop task-manager-jenkins || exit /b 0'
                bat 'docker rm task-manager-jenkins || exit /b 0'
                bat 'docker run -d -p 5001:5000 --name task-manager-jenkins task-manager:jenkins'
            }
        }

        stage('Docker Deploy') {
            steps {
                bat '"C:\\Users\\Asrin banu\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" stop task-manager-jenkins || exit /b 0'
                bat '"C:\\Users\\Asrin banu\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" rm task-manager-jenkins || exit /b 0'
                bat '"C:\\Users\\Asrin banu\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" run -d -p 5001:5000 --name task-manager-jenkins task-manager:jenkins'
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
