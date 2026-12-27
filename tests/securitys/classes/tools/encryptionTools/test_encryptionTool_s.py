"""extra import"""
import unittest

"""core imports"""
from classes.messages.message import Message
from classes.tools.encryptionTools.encryptionTool import *
from tests.commons.commonToolTests_s import *

class Test_encryptionTool_s(CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the EncryptionTool

            heritage:
                CommonToolTests_s

            test scenarios:
                1. Any modified byte: the data is refused
                2. Data cut or lengthened: the data is refused
                3. The same data never gives two times the same result
                4. A close secret key does not read the data
                5. The key which encrypts is not the secret key
                6. Bad values never raise an exception
    """

    coreClass = EncryptionTool

    def setUp(self):
        self.lockedTool = EncryptionTool(id=1, toolId=10, toolConfig={"safeMode": True})
        self.secretKey = Message.create_secret_key()

    def test_security_modified_data(self):
        encryptedData = EncryptionTool.encrypt_data(b"close the door", self.secretKey)

        for position in range(len(encryptedData)):
            modifiedData = bytearray(encryptedData)
            modifiedData[position] ^= 1
            assert EncryptionTool.decrypt_data(bytes(modifiedData), self.secretKey) is None, position

    def test_security_cut_data(self):
        encryptedData = EncryptionTool.encrypt_data(b"close the door", self.secretKey)

        for size in range(len(encryptedData)):
            assert EncryptionTool.decrypt_data(encryptedData[:size], self.secretKey) is None, size
        assert EncryptionTool.decrypt_data(encryptedData + b"a", self.secretKey) is None

    def test_security_different_results(self):
        results = {EncryptionTool.encrypt_data(b"light on", self.secretKey) for turn in range(1000)}
        assert len(results) == 1000

        # the random numbers are different too, not only the hidden data
        assert len({result[4:16] for result in results}) == 1000

    def test_security_close_secret_key(self):
        encryptedData = EncryptionTool.encrypt_data(b"light on", self.secretKey)
        closeKey = self.secretKey[:-1] + ("0" if self.secretKey[-1] != "0" else "1")
        for secretKey in (closeKey, self.secretKey + "0", self.secretKey[:-1], self.secretKey.upper() + " "):
            assert EncryptionTool.decrypt_data(encryptedData, secretKey) is None

    def test_security_separated_keys(self):
        encryptionKey = EncryptionTool.create_encryption_key(self.secretKey)
        assert encryptionKey != bytes.fromhex(self.secretKey)
        assert encryptionKey.hex() not in str(self.lockedTool.to_dict())
        assert self.secretKey not in str(self.lockedTool.to_dict())

    def test_security_bad_values(self):
        for value in (None, True, 1, 1.5, "text", [], {}, object(), bytearray(b"SEN1" + b"a" * 50), b"\x00" * 1000):
            assert EncryptionTool.decrypt_data(value, self.secretKey) is None
            assert EncryptionTool.create_encryption_key(value) == b""
            assert EncryptionTool.encrypt_data(b"light on", value) == b""
            assert EncryptionTool.check_secret_key_conformity(value) == False
