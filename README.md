# Deploying IoT infrastructure and data pipeline on AWS

This repository contains materials for a lab project on building a full-fledged IoT (Internet of Things) system. The project demonstrates how physical devices or sensors can communicate securely over the cloud and how to automatically store terabytes of incoming data in a cloud storage (Data Lake) for subsequent analysis.

## 1. System architecture

1. Publisher: A local script that simulates a sensor, generates data, and sends it to the cloud.
2. Broker (AWS IoT Core): A central node that receives messages and checks access rights.
3. Subscriber: A monitoring screen that listens to the same communication channel and instantly displays data.
4. IoT Rule: A cloud trigger that intercepts messages from the channel and calls a handler.
5. AWS Lambda: A serverless function (Python code) that formats data and creates files.
6. Amazon S3: A final, fault-tolerant storage where files are stored permanently.

## 2. Local IoT Scripts (Python)

### Project File Structure
* `publisher.py` — connects to AWS, generates 5 JSON data packets with Cyrillic text, and sends them to the `my/test/topic` topic.
* `subscriber.py` — a constantly running process that subscribes to the `my/test/topic` topic and displays messages as they arrive.
* `cert/` — a folder with embedded security keys:
    * `AmazonRootCA1.pem` — the AWS root certificate.
    * `*-certificate.pem.crt` — the device's digital passport.
    * `*-private.pem.key` — the private encryption key (top secret).

### Path automation (FileNotFoundError protection)
To avoid path conflicts between Windows and Linux (WSL), and to eliminate the need to manually enter long 64-character certificate file IDs, a dynamic scanning block for the `cert` folder has been implemented in both scripts:

```python
import os

CERT_DIR = "/home/levon/workspace/IOT/cert"

files = os.listdir(CERT_DIR)
cert_file = [f for f in files if f.endswith("-certificate.pem.crt")][0]
key_file = [f for f in files if f.endswith("-private.pem.key")][0]

PATH_TO_CERT = os.path.join(CERT_DIR, cert_file)
PATH_TO_KEY = os.path.join(CERT_DIR, key_file)
PATH_TO_ROOT = os.path.join(CERT_DIR, "AmazonRootCA1.pem")