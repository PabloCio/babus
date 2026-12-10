FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

# Prod : pas de --reload, le code est figé dans l'image.
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
