from kafka import KafkaProducer
import pandas as pd
import json
import time

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

df = pd.read_csv("data/airfoil_noise.csv")
for i, row in df.iterrows():
    producer.send('airfoil_noise_topic', row.to_dict())
    time.sleep(0.01)
producer.flush()
print("تم إرسال البيانات إلى Kafka بنجاح!")