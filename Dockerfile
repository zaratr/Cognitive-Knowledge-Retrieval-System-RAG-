FROM python:3.9-slim

WORKDIR /app

# Install system dependencies if needed (e.g. for some pip packages)
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Default command keeps the container running so we can exec into it, 
# or we can default to help. For now, let's just use bash as entry or a placeholder.
CMD ["tail", "-f", "/dev/null"]
