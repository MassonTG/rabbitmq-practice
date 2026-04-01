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

message = "Direct: info повідомлення"
channel.basic_publish(
    exchange='direct_logs',
    routing_key='info',
    body=message
)
print("Надіслано:", message)
connection.close()