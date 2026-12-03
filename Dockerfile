FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy and install python dependencies
COPY pyproject.toml .
RUN pip install --no-cache-dir .

# Copy project code
COPY . .

# Run pre-flight training and benchmark pipeline
RUN python -m src.ml.models.trainer

EXPOSE 8000

CMD ["uvicorn", "src.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
