import boto3
import os

S3_ENDPOINT = os.getenv("S3_ENDPOINT", None)
BUCKET = os.getenv("UPLOAD_BUCKET", "tiqutews-uploads")
REGION = os.getenv("AWS_REGION", "us-east-1")

def s3_client():
    if S3_ENDPOINT:
        return boto3.client("s3", region_name=REGION, endpoint_url=S3_ENDPOINT)
    return boto3.client("s3", region_name=REGION)
