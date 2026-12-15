
import json
import os
import pika


class MessageBrokerAdapter:
    def publish_task(self, task_id: int, zone_id: int) -> None:
        url = os.getenv(
            "RABBITMQ_URL",
            "amqp://guest:guest@localhost:5672/"
        )

        connection = pika.BlockingConnection(
            pika.URLParameters(url)
        )

        try:
            channel = connection.channel()
            channel.queue_declare(
                queue="inventory_tasks",
                durable=True
            )

            message = {
                "task_id": task_id,
                "zone_id": zone_id
            }

            channel.basic_publish(
                exchange="",
                routing_key="inventory_tasks",
                body=json.dumps(message),
                properties=pika.BasicProperties(
                    delivery_mode=2
                )
            )
        finally:
            connection.close()
