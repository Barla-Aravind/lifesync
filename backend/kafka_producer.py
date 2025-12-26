from kafka import KafkaProducer
import json
import os

KAFKA_BROKER = os.getenv("KAFKA_BROKER", "localhost:9092")

class EventPublisher:
    def __init__(self):
        self.producer = KafkaProducer(
            bootstrap_servers=[KAFKA_BROKER],
            value_serializer=lambda v: json.dumps(v).encode('utf-8'),
            auto_create_topics_enable=True
        )
    
    def publish_event(self, topic: str, event: dict):
        """Publish event to Kafka"""
        try:
            self.producer.send(topic, event)
            self.producer.flush()
            return True
        except Exception as e:
            print(f"Error publishing event: {e}")
            return False
    
    def close(self):
        self.producer.close()

# Usage example:
# publisher = EventPublisher()
# publisher.publish_event("user_registered", {"user_id": 1, "username": "john"})
