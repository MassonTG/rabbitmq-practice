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

def callback(ch, method, properties, body):
    print("Fanout queue 1 отримано:", body.decode())  # ← зміна 1
    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_consume(
    queue='fanout_queue_1',  # ← зміна 2
    on_message_callback=callback
)
print("Очікування fanout (queue 1)...")
channel.start_consuming()