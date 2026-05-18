import os
from dotenv import load_dotenv
from minio import Minio
from io import BytesIO

load_dotenv()

client = Minio(
    os.getenv("MINIO_ENDPOINT"),
    access_key=os.getenv("MINIO_ACCESS_KEY"),
    secret_key=os.getenv("MINIO_SECRET_KEY"),
    secure=False
)

BUCKET_NAME = os.getenv("MINIO_BUCKET")


def upload_to_minio(file):
    file_data = file.file.read()

    # create bucket if not exists
    if not client.bucket_exists(BUCKET_NAME):
        client.make_bucket(BUCKET_NAME)

    client.put_object(
        BUCKET_NAME,
        file.filename,
        BytesIO(file_data),
        length=len(file_data),
        content_type=file.content_type
    )

    image_url = f"http://localhost:9000/{BUCKET_NAME}/{file.filename}"

    return file.filename, image_url