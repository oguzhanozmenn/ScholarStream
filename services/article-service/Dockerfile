FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY src/ ./src/

# Python path'ine mevcut dizini ekleyerek modül hatalarını önleyelim
ENV PYTHONPATH=/app

# Doğrudan uvicorn ile başlatıyoruz
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8001"]