import unittest

from imgenc.encryption.base import BaseEncryptor


class DummyEncryptor(BaseEncryptor):
    """Simple XOR-based dummy encryptor for testing BaseEncryptor."""

    def _generate_key(self, **kwargs):
        return kwargs.get("key", 0xAA)

    def _encrypt(self, data, key, **kwargs):
        offset = kwargs.get("offset", 0)
        return bytes((b ^ key ^ offset) for b in data)

    def _decrypt(self, data, key, **kwargs):
        offset = kwargs.get("offset", 0)
        return bytes((b ^ key ^ offset) for b in data)


class TestBaseEncryptor(unittest.TestCase):
    def test_cannot_instantiate_base_directly(self):
        with self.assertRaises(TypeError):
            BaseEncryptor()

    def test_cannot_instantiate_incomplete_subclass(self):
        class MissingDecrypt(BaseEncryptor):
            def _encrypt(self, data, key, **kwargs):
                return data

            def _generate_key(self, **kwargs):
                return b"k"

        with self.assertRaises(TypeError):
            MissingDecrypt()

    def test_name_defaults_to_class_name(self):
        enc = DummyEncryptor()
        self.assertEqual(enc.name, "DummyEncryptor")

    def test_generate_key_encrypt_decrypt_roundtrip_and_timing(self):
        enc = DummyEncryptor()
        plaintext = b"image-bench-payload"

        key, key_time = enc.generate_key(key=0x5A)
        ciphertext, enc_time = enc.encrypt(plaintext, key, offset=0x0F)
        decrypted, dec_time = enc.decrypt(ciphertext, key, offset=0x0F)

        self.assertEqual(key, 0x5A)
        self.assertNotEqual(ciphertext, plaintext)
        self.assertEqual(decrypted, plaintext)

        for duration in (key_time, enc_time, dec_time):
            self.assertIsInstance(duration, float)
            self.assertGreaterEqual(duration, 0.0)


if __name__ == "__main__":
    unittest.main()
