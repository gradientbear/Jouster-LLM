# Use official Python slim image
FROM python:3.11-slim

# Prevent Python from writing pyc files & buffer stdout/stderr
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# system deps for spaCy and other packages
RUN apt-get update && \
    apt-get install -y --no-install-recommends build-essential curl git && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

# copy requirements first for caching
COPY requirements.txt .

RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# download spaCy model
RUN python -m spacy download en_core_web_sm

# copy app
COPY . .

# Expose port for uvicorn
EXPOSE 8000

# Run the app with uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
