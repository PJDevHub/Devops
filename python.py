import os
import paramiko
import subprocess

# Step 1: Pull latest code
print("🚀 Pulling latest code from GitHub...")
subprocess.run(["git", "pull", "origin", "main"], check=True)

# Step 2: Build Docker image
print("🐳 Building Docker image...")
subprocess.run(["docker", "build", "-t", "myapp:latest", "."], check=True)

# Step 3: Push Docker image to Docker Hub
print("📦 Pushing image to Docker Hub...")
subprocess.run(["docker", "tag", "myapp:latest", "your_dockerhub_username/myapp:latest"], check=True)
subprocess.run(["docker", "push", "your_dockerhub_username/myapp:latest"], check=True)

# Step 4: Deploy on remote server using SSH
print("⚙️  Deploying on remote server...")
hostname = "your.server.ip"
username = "ubuntu"
key_path = "/path/to/ssh/key.pem"

ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh.connect(hostname, username=username, key_filename=key_path)

commands = [
    "docker pull your_dockerhub_username/myapp:latest",
    "docker stop myapp || true",
    "docker rm myapp || true",
    "docker run -d --name myapp -p 80:80 your_dockerhub_username/myapp:latest"
]

for cmd in commands:
    print(f"Running: {cmd}")
    stdin, stdout, stderr = ssh.exec_command(cmd)
    print(stdout.read().decode(), stderr.read().decode())

ssh.close()
print("✅ Deployment complete!")
