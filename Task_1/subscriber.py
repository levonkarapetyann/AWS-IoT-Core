import time
from awsiot import mqtt_connection_builder
from awscrt import mqtt
import os

CERT_DIR = "/home/levon/workspace/IOT/Task_1/cert"

files = os.listdir(CERT_DIR)
cert_file = [f for f in files if f.endswith("-certificate.pem.crt")][0]
key_file = [f for f in files if f.endswith("-private.pem.key")][0]


ENDPOINT = "a1rvvg1do0vhiz-ats.iot.us-east-1.amazonaws.com"
PATH_TO_CERT = os.path.join(CERT_DIR, cert_file)
PATH_TO_KEY = os.path.join(CERT_DIR, key_file)
PATH_TO_ROOT = os.path.join(CERT_DIR, "AmazonRootCA1.pem")
CLIENT_ID = "subscriber_client"
TOPIC = "my/task_1/topic"

def on_message_received(topic, payload, dup, qos, retain, **kwargs):
    print(f"Received message from topic [{topic}]: {payload.decode('utf-8')}")

print("Connecting to AWS IoT Core...")

mqtt_connection = mqtt_connection_builder.mtls_from_path(
    endpoint=ENDPOINT,
    cert_filepath=PATH_TO_CERT,
    pri_key_filepath=PATH_TO_KEY,
    ca_filepath=PATH_TO_ROOT,
    client_id=CLIENT_ID,
    clean_session=False,
    keep_alive_secs=30
)

connect_future = mqtt_connection.connect()
connect_future.result()
print("Successfully connected!")

print(f"Subscribe to this topic: {TOPIC}...")
subscribe_future, packet_id = mqtt_connection.subscribe(
    topic=TOPIC,
    qos=mqtt.QoS.AT_LEAST_ONCE,
    callback=on_message_received
)
subscribe_future.result()
print("Subscription active. Waiting for messages... (Press Ctrl+C to exit)")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\nShutdown...")
    disconnect_future = mqtt_connection.disconnect()
    disconnect_future.result()
    print("Disabled.")