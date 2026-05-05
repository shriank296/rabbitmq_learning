import pika

credentials = pika.PlainCredentials("user", "password")

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host="localhost", credentials=credentials),
)
channel = connection.channel()


channel.queue_declare(queue="hello", durable=True, arguments={"x-queue-type": "quorum"})

channel.basic_publish(exchange="", routing_key="hello", body="hello-world")

print("sent hello world")

connection.close()
