import json
from kafka import KafkaProducer
from kafka_service.producer.config import KafkaConfig

bootstrap_servers: str = "localhost:9092"

config = KafkaConfig()
producer = KafkaProducer(
    bootstrap_servers=[config.bootstrap_servers],
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
    key_serializer=lambda v: v.encode("utf-8") if v else None,
    acks=config.acks,
    retries=config.retries,
)

# class SimpleProducer:
#     def __init__(self, config: KafkaConfig):
#         self.config = config
#         self.producer = KafkaProducer(
#             bootstrap_servers=config.bootstrap_servers,
#             value_serializer=lambda v: json.dumps(v).encode("utf-8"),
#             acks=config.acks,
#             retries=config.retries,
#         )

#     def send_message(self, key: str = None, value: dict = None):
#         """Send a single message to Kafka"""
#         future = self.producer.send(
#             self.config.topic, key=key.encode("utf-8") if key else None, value=value
#         )

#         # Wait for confirmation
#         try:
#             record_metadata = future.get(timeout=10)
#             print(f"Message sent to: {record_metadata.topic}")
#             print(f"Partition: {record_metadata.partition}")
#             print(f"Offset: {record_metadata.offset}")
#             return record_metadata
#         except Exception as e:
#             print(f"Error sending message: {e}")
#             return None

#     def send_messages(self, messages: list):
#         """Send multiple messages"""
#         for i, message in enumerate(messages):
#             self.send_message(key=f"key-{i}", value=message)
#             time.sleep(0.5)  # Small delay

#     def close(self):
#         self.producer.flush()
#         self.producer.close()


# if __name__ == "__main__":
#     config = KafkaConfig()
#     producer = SimpleProducer(config)

#     # Send some test messages
#     test_messages = [
#         {"type": "greeting", "message": "Hello Kafka!", "timestamp": time.time()},
#         {"type": "info", "message": "This is a test message", "timestamp": time.time()},
#         {"type": "goodbye", "message": "Goodbye for now!", "timestamp": time.time()},
#     ]

#     producer.send_messages(test_messages)
#     producer.close()
