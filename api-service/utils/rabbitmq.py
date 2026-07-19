import pika
import json
import uuid
from utils.config import BROKER_HOST, BROKER_PORT, BROKER_USER, BROKER_PASSWORD


async def publish_message(queue_name, request_id):
    try:
        credentials = pika.PlainCredentials(BROKER_USER, BROKER_PASSWORD)
        parameters = pika.ConnectionParameters(
            host=BROKER_HOST,
            port=BROKER_PORT,
            credentials=credentials
        )


        with pika.BlockingConnection(parameters) as connection:
            channel = connection.channel()

            channel.queue_declare(queue='email_queue', durable=True)

            task_id = str(uuid.uuid4())

            celery_body = [
                [],
                {"request_id": request_id}, 
                {"callbacks": None, "errbacks": None, "chain": None, "chord": None}
            ]

            headers = {
                'lang': 'py',
                'task': 'tasks.send_welcome_email',  # MUST match the function path in Celery
                'id': task_id,
                'root_id': task_id,
                'parent_id': None,
                'group': None,
            }

            channel.basic_publish(
                exchange='default',
                routing_key='email',
                body=json.dumps(celery_body).encode('utf-8'),
                properties=pika.BasicProperties(
                    content_type='application/json',
                    content_encoding='utf-8',
                    correlation_id=task_id,
                    headers=headers,
                    delivery_mode=pika.DeliveryMode.Persistent
                )
            )

            print(f"[x] Sent: '{request_id}'")
        return True
    except:
        return False

