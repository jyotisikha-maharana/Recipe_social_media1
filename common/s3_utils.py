import boto3
from django.conf import settings
from botocore.exceptions import ClientError


def upload_to_s3(file_path, s3_key):
    """
    Upload a file to S3
    """
    try:
        s3_client = boto3.client(
            's3',
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
            region_name=settings.AWS_REGION
        )
        
        s3_client.upload_file(file_path, settings.AWS_S3_BUCKET, s3_key)
        return f"https://{settings.AWS_S3_BUCKET}.s3.{settings.AWS_REGION}.amazonaws.com/{s3_key}"
    except ClientError as e:
        print(f"Error uploading to S3: {e}")
        return None

