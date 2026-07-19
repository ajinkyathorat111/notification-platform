import pika
import json


async def publish_message(queue_name, message):
    try:
        parameters = pika.ConnectionParameters(
            host='127.0.0.1',
            port=5672,
            # credentials=pika.PlainCredentials('guest', 'guest') # Uncomment if using non-default auth
        )


        with pika.BlockingConnection(parameters) as connection:
            channel = connection.channel()

            channel.queue_declare(queue='modern_queue', durable=True)

            # message = "Hello, robust RabbitMQ from Python!"

            channel.basic_publish(
                exchange='',
                routing_key='modern_queue',
                body=json.dumps(message).encode('utf-8'),
                properties=pika.BasicProperties(
                    delivery_mode=pika.DeliveryMode.Persistent
                )
            )

            print(f"[x] Sent: '{message}'")
        return True
    except:
        return False

