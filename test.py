from confluent_kafka import Producer

conf = {
    'bootstrap.servers': 'localhost:9092',  # Kafka broker address
    'client.id': 'test-producer'
}

try:
    p = Producer(conf)
    print("✅ Kafka Producer created successfully.")
    p.produce('test-topic', key='key1', value='hello world')
    p.flush()
    print("✅ Message sent successfully to Kafka.")
except Exception as e:
    print("❌ Failed to connect or send message:", e)
