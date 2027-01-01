import boto3
from botocore.exceptions import ClientError

from django.conf import settings

from .storage import StorageAdapter, StorageError, StoredObject


class S3StorageAdapter(StorageAdapter):
    def __init__(self) -> None:
        if not settings.S3_BUCKET:
            raise StorageError("S3_BUCKET is not configured")
        kwargs = {"region_name": settings.S3_REGION}
        if settings.S3_ENDPOINT_URL:
            kwargs["endpoint_url"] = settings.S3_ENDPOINT_URL
        if settings.S3_ACCESS_KEY and settings.S3_SECRET_KEY:
            kwargs.update(
                aws_access_key_id=settings.S3_ACCESS_KEY,
                aws_secret_access_key=settings.S3_SECRET_KEY,
            )
        self.client = boto3.client(
            "s3",
            use_ssl=settings.S3_USE_SSL,
            **kwargs,
        )
        self.bucket = settings.S3_BUCKET

    def upload(self, *, key: str, stream, content_type: str, size: int) -> StoredObject:
        try:
            self.client.upload_fileobj(
                stream,
                self.bucket,
                key,
                ExtraArgs={"ContentType": content_type, "ServerSideEncryption": "AES256"},
            )
        except ClientError as exc:
            raise StorageError("Upload failed") from exc
        return StoredObject(key=key, content_type=content_type, size=size)

    def metadata(self, *, key: str) -> StoredObject:
        try:
            result = self.client.head_object(Bucket=self.bucket, Key=key)
        except ClientError as exc:
            raise StorageError("Object not found") from exc
        return StoredObject(
            key=key,
            content_type=result.get("ContentType", "application/octet-stream"),
            size=int(result["ContentLength"]),
        )

    def signed_download_url(self, *, key: str, expires_seconds: int = 300) -> str:
        if expires_seconds < 1 or expires_seconds > 900:
            raise StorageError("Invalid signed URL expiry")
        try:
            return self.client.generate_presigned_url(
                "get_object",
                Params={"Bucket": self.bucket, "Key": key},
                ExpiresIn=expires_seconds,
            )
        except ClientError as exc:
            raise StorageError("Could not authorize download") from exc

    def delete(self, *, key: str) -> None:
        try:
            self.client.delete_object(Bucket=self.bucket, Key=key)
        except ClientError as exc:
            raise StorageError("Delete failed") from exc
