import json
import boto3
from datetime import datetime

s3 = boto3.client('s3')

def lambda_handler(event, context):
    print("Received an event from IoT Core: " + json.dumps(event, indent=2))
    
    bucket_name = "iot-core-task"
    
    filename = f"iot_messages/msg_{datetime.now().strftime('%Y%m%d_%H%M%S_%f')}.json" #Uniqe file

    file_content = json.dumps(event, ensure_ascii=False, indent=4)

    try:
        s3.put_object(
            Bucket = bucket_name,
            Key = filename,
            Body = file_content,
            ContentType = 'application/json'
        )
        print(f"File {filename} successfully saved to S3")
        return {
            'statusCode': 200,
            "headers": {
                "Content-Type": "application/json"
            },
            'body': 'Data successfully written to S3'
        }

    except Exception as e:
        print(f"Error writing to S3: {str(e)}")
        raise e
