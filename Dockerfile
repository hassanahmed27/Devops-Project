# 1. Start from the official slim Python image (fixed version = same build every time).
FROM python:3.14.11-slim

# 2. Settings for Python and Flask inside the container.
#    PYTHONDONTWRITEBYTECODE: do not create .pyc files.
#    PYTHONUNBUFFERED: print logs straight away, so "docker logs" shows them.
#    FLASK_DEBUG=0: debug mode is off (never run debug mode in a container).
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    FLASK_DEBUG=0

# 3. All following commands run inside /app.
WORKDIR /app

# 4. Copy only requirements.txt first and install packages.
#    Docker caches this layer, so packages are reinstalled only when
#    requirements.txt changes, not every time the code changes.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. Now copy the rest of the code (files in .dockerignore are skipped).
COPY . .

# 6. Document that the app listens on port 5000.
EXPOSE 5000

# 7. Start the app (app.py runs on 0.0.0.0:5000 with debug off).
CMD ["python", "app.py"]
