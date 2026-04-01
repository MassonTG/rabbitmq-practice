import os
from dotenv import load_dotenv
import pika

load_dotenv()

connection = pika.BlockingConnection(
    pika.ConnectionParameters(
        host=os.getenv('RABBITMQ_HOST'),
        credentials=pika.PlainCredentials(
            os.getenv('RABBITMQ_USER'),
            os.getenv('RABBITMQ_PASS')
        )
    )
)
channel = connection.channel()

arguments = {
    'x-max-length': 5,
    'x-message-ttl': 30000,
    'x-overflow': 'drop-head'
}

channel.queue_declare(
    queue='ttl_queue',
    durable=True,
    arguments=arguments
)

# Надсилаємо 7 повідомлень (більше ніж x-max-length=5)
for i in range(1, 8):
    message = f"Повідомлення {i}"
    channel.basic_publish(
        exchange='',
        routing_key='ttl_queue',
        body=message
    )
    print(f"Надіслано: {message}")

print("Черга обмежена 5 повідомленнями — перші 2 видалено (drop-head)")
connection.close()