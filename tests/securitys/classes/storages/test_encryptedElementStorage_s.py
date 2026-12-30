"""extra import"""
import unittest

"""core imports"""
from classes.storages.encryptedElementStorage import *
from tests.commons.testHelpers.testStorages import *


class Test_encryptedElementStorage_s(StoragesTests, unittest.TestCase):
    """
        security testing class of the EncryptedElementStorage

            heritage:
                StoragesTests

            test list:
                content of the file
                key never exported
    """

    def test_security_content_of_the_file(self):
        storage = self.create_storage()
        assert storage.save_element({"uuid": "a", "name": "valeur-secrete"}) == True

        with open(storage.storagePath, "rb") as savedFile:
            content = savedFile.read()
        assert b"valeur-secrete" not in content
        assert SecretKeyTool.is_secret_key_file_protected(storage.storagePath) == True
        assert SecretKeyTool.is_secret_key_file_protected(os.path.join(self.directory, "elements", "elements.key")) == True

        # a modified file is refused, and never replaced
        with open(storage.storagePath, "wb") as savedFile:
            savedFile.write(content[:-1] + b"x")
        assert (storage.is_ready(), storage.read_elements(), storage.save_element({"uuid": "b"})) == (False, None, False)

    def test_security_key_never_exported(self):
        storage = self.create_storage()

        for exported in [str(storage), storage.to_json()]:
            assert storage._storageKey not in exported