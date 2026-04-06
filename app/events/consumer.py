from aiokafka import AIOKafkaConsumer
import asyncio

async def consume():
    consumer = AIOKafkaConsumer(
        'order_created',
        bootstrap_servers='localhost:9092'
    )
    await consumer.start()
    try:
        async for msg in consumer:
            print("Received message:", msg.value.decode('utf-8'))
    finally:
        await consumer.stop()
