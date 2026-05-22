import time
import json
from awsiot import mqtt_connection_builder
from awscrt import mqtt
import os

CERT_DIR = "/home/levon/workspace/IOT/Task_2/cert"

files = os.listdir(CERT_DIR)
cert_file = [f for f in files if f.endswith("-certificate.pem.crt")][0]
key_file = [f for f in files if f.endswith("-private.pem.key")][0]


ENDPOINT = "a1rvvg1do0vhiz-ats.iot.us-east-1.amazonaws.com"
PATH_TO_CERT = os.path.join(CERT_DIR, cert_file)
PATH_TO_KEY = os.path.join(CERT_DIR, key_file)
PATH_TO_ROOT = os.path.join(CERT_DIR, "AmazonRootCA1.pem")
CLIENT_ID = "publisher_client"
TOPIC = "my/task_2/topic"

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

for i in range(1, 6):
    message = {"message": f"Hello my subscriber in Task_2, this is message №{i}", "counter": i}
    message_json = json.dumps(message, ensure_ascii=False)
    
    print(f"Post to topic {TOPIC}: {message_json}")
    mqtt_connection.publish(
        topic=TOPIC,
        payload=message_json,
        qos=mqtt.QoS.AT_LEAST_ONCE
    )
    time.sleep(2)

print("All messages sent. Disabling...")
disconnect_future = mqtt_connection.disconnect()
disconnect_future.result()
print("Disabled")
