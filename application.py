# Entry point for AWS Elastic Beanstalk (see .ebextensions/python.config)
from app import app as application

if __name__ == "__main__":
    application.run(host="0.0.0.0")
