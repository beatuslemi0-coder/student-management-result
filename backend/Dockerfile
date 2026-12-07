# Kutumia Python 3.12
FROM python:3.12-slim

# Kuweka working directory ndani ya container
WORKDIR /app

# Kuzuia Python kutengeneza cache files
ENV PYTHONDONTWRITEBYTECODE=1

# Kuonyesha output ya Python moja kwa moja
ENV PYTHONUNBUFFERED=1

# Kunakili requirements.txt
COPY requirements.txt .

# Kufunga dependencies za backend
RUN pip install --no-cache-dir -r requirements.txt

# Kunakili mafaili yote ya application
COPY . .

# Kufungua port ya FastAPI
EXPOSE 8000

# Kuanzisha FastAPI server
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]