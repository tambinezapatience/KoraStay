from abc import ABC, abstractmethod
from dataclasses import dataclass
import posixpath
import re
from typing import BinaryIO


class StorageError(Exception):
    pass


@dataclass(frozen=True)
class StoredObject:
    key: str
    content_type: str
    size: int


class StorageAdapter(ABC):
    @abstractmethod
    def upload(self, *, key: str, stream: BinaryIO, content_type: str, size: int) -> StoredObject:
        raise NotImplementedError

    @abstractmethod
    def metadata(self, *, key: str) -> StoredObject:
        raise NotImplementedError

    @abstractmethod
    def signed_download_url(self, *, key: str, expires_seconds: int = 300) -> str:
        raise NotImplementedError

    @abstractmethod
    def delete(self, *, key: str) -> None:
        raise NotImplementedError


def tenant_object_key(*, hotel_id: int, category: str, filename: str) -> str:
    if hotel_id <= 0:
        raise ValueError("hotel_id must be positive")
    safe_category = re.sub(r"[^A-Za-z0-9_-]", "-", category).strip("-")
    safe_name = posixpath.basename(filename).replace("\\", "")
    safe_name = re.sub(r"[^A-Za-z0-9._-]", "-", safe_name).strip(".")
    if not safe_category or not safe_name:
        raise ValueError("Invalid storage key")
    return f"hotels/{hotel_id}/{safe_category}/{safe_name}"


class InMemoryStorage(StorageAdapter):
    def __init__(self) -> None:
        self.objects: dict[str, StoredObject] = {}

    def upload(self, *, key: str, stream: BinaryIO, content_type: str, size: int) -> StoredObject:
        if size < 0 or size > 25 * 1024 * 1024:
            raise StorageError("Invalid object size")
        stream.read(size)
        value = StoredObject(key=key, content_type=content_type, size=size)
        self.objects[key] = value
        return value

    def metadata(self, *, key: str) -> StoredObject:
        try:
            return self.objects[key]
        except KeyError as exc:
            raise StorageError("Object not found") from exc

    def signed_download_url(self, *, key: str, expires_seconds: int = 300) -> str:
        self.metadata(key=key)
        if expires_seconds < 1 or expires_seconds > 900:
            raise StorageError("Invalid signed URL expiry")
        return f"memory://{key}?expires={expires_seconds}"

    def delete(self, *, key: str) -> None:
        self.objects.pop(key, None)
