FROM python:3.12-slim
WORKDIR /app
COPY eudeploy ./eudeploy
CMD ["python3", "-m", "unittest", "discover", "-s", "eudeploy", "-p", "test_*.py", "-v"]
