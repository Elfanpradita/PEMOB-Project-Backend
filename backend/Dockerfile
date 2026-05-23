FROM python:3.10-slim

WORKDIR /app

# Salin requirements dan install library
COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Salin file python utama
COPY app.py app.py

# PAKSA SALIN FOLDER TEMPLATES BESERTA ISINYA
COPY templates/ /app/templates/

CMD ["python", "-m", "flask", "run", "--host=0.0.0.0"]