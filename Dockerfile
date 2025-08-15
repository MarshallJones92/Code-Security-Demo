# Vulnerable Dockerfile for Security Training

# Vulnerability: Using latest tag instead of specific version
FROM python:latest

# Vulnerability: Running as root user
USER root

# Vulnerability: Hardcoded secrets in environment variables
ENV AWS_ACCESS_KEY_ID=AKIAIOSFODNN7EXAMPLE
ENV AWS_SECRET_ACCESS_KEY=wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY
ENV DATABASE_PASSWORD=password123

WORKDIR /app

# Vulnerability: Copying entire context including sensitive files
COPY . .

# Vulnerability: Installing packages as root without version pinning
RUN pip install -r requirements.txt

# Vulnerability: Exposing application on all interfaces
EXPOSE 5000

# Vulnerability: Running application as root
CMD ["python", "app.py"]
