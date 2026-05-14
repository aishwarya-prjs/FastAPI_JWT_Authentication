from minio import Minio

client = Minio(
    "127.0.0.1:9000",
    access_key="minioadmin",
    secret_key="minioadmin",
    secure=False
)

BUCKET_NAME = "id-card-images"


def upload_to_minio(file_path, file_name):

    client.fput_object(
        BUCKET_NAME,
        file_name,
        file_path
    )

    image_url = f"http://127.0.0.1:9000/{BUCKET_NAME}/{file_name}"

    return image_url