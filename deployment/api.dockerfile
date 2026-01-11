
FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app/ ./app/
COPY model/ ./model/

# Set environment variables
ENV PYTHONPATH=/app

# Expose port
EXPOSE 5000

# Command
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app.main:app"]
