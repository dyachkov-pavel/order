from dataclasses import dataclass


@dataclass
class KafkaConfig:
    bootstrap_servers: str = "localhost:9092"
    topic: str = "orders-created-topic"

    # Producer specific config
    acks: str = "all"  # Ждем подтверждения от всех реплик
    retries: int = 3  # Количество попыток повторной отправки
