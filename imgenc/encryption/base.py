from abc import ABC, abstractmethod
from typing import Any

from imgenc.utils import timer


class BaseEncryptor(ABC):
    """Abstract base class for encryption/decryption algorithms."""

    @property
    def name(self) -> str:
        return self.__class__.__name__

    @timer
    def encrypt(self, data: Any, key: Any, **kwargs: Any) -> tuple[Any, float]:
        """Encrypt `data` with `key` and return `(ciphertext, elapsed_seconds)`."""
        return self._encrypt(data, key, **kwargs)

    @timer
    def decrypt(self, data: Any, key: Any, **kwargs: Any) -> tuple[Any, float]:
        """Decrypt `data` with `key` and return `(plaintext, elapsed_seconds)`."""
        return self._decrypt(data, key, **kwargs)

    @timer
    def generate_key(self, **kwargs: Any) -> tuple[Any, float]:
        """Generate a key for this algorithm and return `(key, elapsed_seconds)`."""
        return self._generate_key(**kwargs)

    @abstractmethod
    def _encrypt(self, data: Any, key: Any, **kwargs: Any) -> Any:
        """Implement algorithm-specific encryption."""

    @abstractmethod
    def _decrypt(self, data: Any, key: Any, **kwargs: Any) -> Any:
        """Implement algorithm-specific decryption."""

    @abstractmethod
    def _generate_key(self, **kwargs: Any) -> Any:
        """Implement algorithm-specific key generation."""
