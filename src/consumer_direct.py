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
    print("Direct отримано:", body.decode())
    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_consume(
    queue='direct_info_queue',
    on_message_callback=callback
)
print("Очікування direct-повідомлень...")
channel.start_consuming()