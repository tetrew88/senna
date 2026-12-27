"""extra import"""
import hashlib
import hmac
import unittest
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.tools.encryptionTools import encryptionTool as encryptionToolModule
from classes.tools.encryptionTools.encryptionTool import *
from tests.commons.commonClassTests_u import *

SECRET_KEY = "0123456789abcdef" * 4

class Test_encryptionTool_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the EncryptionTool

            heritage:
                CommonClassTests_u

            attribute:
                encryptionTool: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        check methods
                        encryption methods
    """

    coreClass = EncryptionTool

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.encryptionTool = EncryptionTool(
            id=1,
            toolId=10,
            toolConfig={"timeout": 5},
            readOnly=False
        )
        self.instance = self.encryptionTool

    def test_class_conformity(self):
        assert isinstance(self.encryptionTool, EncryptionTool)
        assert isinstance(self.encryptionTool, Tool)
        assert self.encryptionTool.isConform == True

    def test_creation(self):
        assert self.encryptionTool.toolId == 10
        assert self.encryptionTool.toolType == "encryptionTool"
        assert self.encryptionTool.toolName == "EncryptionTool"
        assert self.encryptionTool.toolVersion == "1.0.0"
        assert self.encryptionTool.toolConfig == {"timeout": 5}
        assert self.encryptionTool.classType == "EncryptionTool"
        assert self.encryptionTool.className == "EncryptionTool"
        assert self.encryptionTool.description == "instance of encryption tool"
        assert EncryptionTool().toolId == 1
        assert EncryptionTool().readOnly == True

        with self.assertRaises(TypeError):
            EncryptionTool(toolId="bad")

    """check methods"""
    def test_check_secret_key_conformity(self):
        for secretKey in ("a" * 32, "é" * 40, SECRET_KEY):
            assert EncryptionTool.check_secret_key_conformity(secretKey) == True, secretKey
        for secretKey in (None, "", "a" * 31, b"a" * 64, "\ud800" * 40):
            assert EncryptionTool.check_secret_key_conformity(secretKey) == False

    def test_check_encrypted_data_conformity(self):
        assert EncryptionTool.check_encrypted_data_conformity(EncryptionTool.encrypt_data(b"", SECRET_KEY)) == True
        assert EncryptionTool.check_encrypted_data_conformity(b"SEN1" + b"a" * 28) == True

        for encryptedData in (None, "SEN1" + "a" * 28, b"", b"SEN1", b"SEN1" + b"a" * 27, b"SEN2" + b"a" * 28, b"a" * 100):
            assert EncryptionTool.check_encrypted_data_conformity(encryptedData) == False, encryptedData

    """encryption methods"""
    def test_create_encryption_key(self):
        encryptionKey = EncryptionTool.create_encryption_key(SECRET_KEY)
        assert len(encryptionKey) == 32
        assert EncryptionTool.create_encryption_key(SECRET_KEY) == encryptionKey
        assert EncryptionTool.create_encryption_key("b" * 64) != encryptionKey

        # same result with python alone: the method of the standard rfc 5869
        firstKey = hmac.new(b"\x00" * 32, SECRET_KEY.encode(), hashlib.sha256).digest()
        assert encryptionKey == hmac.new(firstKey, b"senna encryption" + b"\x01", hashlib.sha256).digest()

        assert EncryptionTool.create_encryption_key("short") == b""
        with mock.patch.object(encryptionToolModule, "HKDF", side_effect=ValueError()):
            assert EncryptionTool.create_encryption_key(SECRET_KEY) == b""

    def test_encrypt_data(self):
        encryptedData = EncryptionTool.encrypt_data(b"light on", SECRET_KEY)
        assert encryptedData.startswith(b"SEN1")
        assert len(encryptedData) == 4 + 12 + len(b"light on") + 16
        assert b"light on" not in encryptedData

        for data, secretKey in ((None, SECRET_KEY), ("light on", SECRET_KEY), (b"light on", "short"), (b"light on", None)):
            assert EncryptionTool.encrypt_data(data, secretKey) == b""

        with mock.patch.object(encryptionToolModule, "ChaCha20Poly1305", side_effect=ValueError()):
            assert EncryptionTool.encrypt_data(b"light on", SECRET_KEY) == b""

    def test_decrypt_data(self):
        for data in (b"", b"light on", bytes(range(256)), "température".encode()):
            assert EncryptionTool.decrypt_data(EncryptionTool.encrypt_data(data, SECRET_KEY), SECRET_KEY) == data

        encryptedData = EncryptionTool.encrypt_data(b"light on", SECRET_KEY)
        for badData, secretKey in ((None, SECRET_KEY), (b"light on", SECRET_KEY), (encryptedData, "b" * 64), (encryptedData, "short"), (encryptedData, None)):
            assert EncryptionTool.decrypt_data(badData, secretKey) is None

    def test_format_of_the_encrypted_data(self):
        # a data encrypted by an old version of senna must stay readable: this one never changes
        with mock.patch.object(encryptionToolModule.secrets, "token_bytes", return_value=b"0123456789ab"):
            encryptedData = EncryptionTool.encrypt_data(b"light on", SECRET_KEY)

        assert encryptedData.hex() == "53454e3130313233343536373839616261b19016cf245022a94b310c399157920273910d6623732a"
        assert EncryptionTool.decrypt_data(encryptedData, SECRET_KEY) == b"light on"
