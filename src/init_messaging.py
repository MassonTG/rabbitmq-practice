import os
from dotenv import load_dotenv
import pika

load_dotenv()
# Встановлення з’єднання з RabbitMQ, запущеним на локальному хості
connection = pika.BlockingConnection(
    pika.ConnectionParameters(
        host=os.getenv('RABBITMQ_HOST'),
        credentials=pika.PlainCredentials(
            os.getenv('RABBITMQ_USER'),
            os.getenv('RABBITMQ_PASS')
        )
    )
)
# Створення каналу. На каналі виконуються всі операції: декларування обмінників,
# створення черг, надсилання й отримання повідомлень
channel = connection.channel()
# ==================================================
# 1. Direct exchange
# ==================================================
# Створюємо обмінник типу direct. Повідомлення буде доставлене в чергу
# коли routing key точно збігається з ключем, яким чергу прив’язано
channel.exchange_declare(
exchange='direct_logs',
exchange_type='direct',
durable=True
)
# Декларуємо чергу та робимо її стійкою (durable=True)
channel.queue_declare(
queue='direct_info_queue',
durable=True
)
# Зв’язуємо чергу з обмінником. Повідомлення з ключем "info" потраплять у цю чергу
channel.queue_bind(
exchange='direct_logs',
queue='direct_info_queue',
routing_key='info'
)

# Створюємо обмінник типу topic, який підтримує шаблони
channel.exchange_declare(
exchange='topic_logs',

exchange_type='topic',
durable=True
)
# Черга для повідомлень, що відповідають шаблону system.*
channel.queue_declare(
queue='topic_system_queue',
durable=True
)
# Зв’язок з шаблоном routing_key. Сюди потраплять system.info, system.warning тощо
channel.queue_bind(
exchange='topic_logs',
queue='topic_system_queue',
routing_key='system.*'
)

# Обмінник типу fanout розсилає кожне повідомлення у всі прив’язані черги
channel.exchange_declare(
exchange='broadcast_logs',
exchange_type='fanout',
durable=True
)
# Створюємо дві черги для демонстрації broadcast
channel.queue_declare(
queue='fanout_queue_1',
durable=True
)
channel.queue_declare(
queue='fanout_queue_2',
durable=True
)
# Прив’язуємо обидві черги до обмінника broadcast_logs
channel.queue_bind(
exchange='broadcast_logs',
queue='fanout_queue_1'
)
channel.queue_bind(
exchange='broadcast_logs',
queue='fanout_queue_2'
)
print("Обмінники, черги та зв’язки успішно створені")
connection.close()