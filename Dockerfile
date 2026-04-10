# ENTRO-QUANTUM Dockerfile
# E-LAB-07: Entropic Collapse in Probabilistic State Spaces

FROM python:3.11-slim

LABEL maintainer="Samir Baladi <gitdeeper@gmail.com>"
LABEL description="ENTRO-QUANTUM: Entropic Collapse in Probabilistic State Spaces"
LABEL version="1.0.0"
LABEL doi="10.5281/zenodo.19478805"

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .
COPY requirements-dev.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy package
COPY . .

# Install ENTRO-QUANTUM
RUN pip install -e .

# Create results directory
RUN mkdir -p /app/results

# Default command
ENTRYPOINT ["python", "bin/run_simulation.py"]

# Default arguments
CMD ["--steps", "500", "--hbar", "0.1", "--mass", "1.0", "--omega", "2.0"]
