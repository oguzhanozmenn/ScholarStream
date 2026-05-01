import os
import pika
import time
import google.generativeai as genai


# Logların anında terminale düşmesi için print fonksiyonunu güncelleyelim
def log(message):
    print(message, flush=True)


# API Key kontrolü
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    log("HATA: GOOGLE_API_KEY bulunamadı!")
else:
    genai.configure(api_key=api_key)
    log("Gemini API yapılandırıldı.")


def start_worker():
    host = os.getenv("RABBITMQ_HOST", "rabbitmq")
    log(f"RabbitMQ'ya bağlanılıyor: {host}...")

    while True:
        try:
            connection = pika.BlockingConnection(
                pika.ConnectionParameters(host=host, heartbeat=600, blocked_connection_timeout=300)
            )
            channel = connection.channel()
            channel.queue_declare(queue='analysis_queue', durable=True)

            log(" [*] Analiz servisi başlatıldı. Mesaj bekleniyor...")

            def callback(ch, method, properties, body):
                log(f" [x] Mesaj alındı: {body.decode()}")
                # Analiz mantığı (Gemini işlemleri) buraya gelecek
                log(" [v] İşlem tamamlandı, onay gönderiliyor.")
                ch.basic_ack(delivery_tag=method.delivery_tag)

            channel.basic_consume(queue='analysis_queue', on_message_callback=callback)
            channel.start_consuming()

        except pika.exceptions.AMQPConnectionError:
            log("RabbitMQ henüz hazır değil, 5 saniye içinde tekrar denenecek...")
            time.sleep(5)
            continue
        except Exception as e:
            log(f"KRİTİK HATA: {e}")
            time.sleep(5)
            continue


if __name__ == "__main__":
    start_worker()