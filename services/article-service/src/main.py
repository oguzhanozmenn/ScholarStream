from fastapi import FastAPI, UploadFile, File, Header
import pika
import os
import json

app = FastAPI()

# RabbitMQ Bağlantı Ayarları
RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "rabbitmq")


@app.post("/upload")
async def upload_article(
        authorization: str = Header(None),
        file: UploadFile = File(...)
):
    # 1. RabbitMQ'ya bağlan
    try:
        connection = pika.BlockingConnection(
            pika.ConnectionParameters(host=RABBITMQ_HOST)
        )
        channel = connection.channel()

        # 2. Kuyruğu tanımla (analysis-service ile aynı isim olmalı)
        channel.queue_declare(queue='analysis_queue', durable=True)

        # 3. Mesaj içeriğini hazırla
        message = {
            "filename": file.filename,
            "status": "uploaded",
            "message": "Yeni makale analize hazır"
        }

        # 4. Mesajı kuyruğa gönder
        channel.basic_publish(
            exchange='',
            routing_key='analysis_queue',
            body=json.dumps(message),
            properties=pika.BasicProperties(
                delivery_mode=2,  # Mesajın kalıcı olmasını sağlar
            )
        )
        connection.close()

        print(f" [x] Mesaj RabbitMQ'ya gönderildi: {file.filename}", flush=True)

    except Exception as e:
        print(f"HATA (RabbitMQ): {e}", flush=True)
        return {"status": "error", "message": "Mesaj kuyruğuna ulaşılamadı"}

    return {"status": "success", "filename": file.filename}