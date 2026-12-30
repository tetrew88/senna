"""extra import"""
import unittest

"""core imports"""
from classes.users.userStorages.encryptedUserStorage import *
from tests.commons.testHelpers.testUsers import *

class Test_encryptedUserStorage_s(UsersTests, unittest.TestCase):
    """
        security testing class of the EncryptedUserStorage

            heritage:
                UsersTests

            test list:
                content of the file
                key never exported
    """

    def test_security_content_of_the_file(self):
        storage = self.create_storage()
        user = User(userName="tetrew", readOnly=False)
        assert user.set_password(PASSWORD) == True
        assert storage.save_user(user) == True

        with open(storage.storagePath, "rb") as savedFile:
            content = savedFile.read()
        for secret in [b"tetrew", PASSWORD.encode(), b"scrypt"]:
            assert secret not in content
        assert SecretKeyTool.is_secret_key_file_protected(storage.storagePath) == True
        assert SecretKeyTool.is_secret_key_file_protected(os.path.join(self.directory, "users", USERS_KEY_FILE_NAME)) == True

        # a modified file is refused
        with open(storage.storagePath, "wb") as savedFile:
            savedFile.write(content[:-1] + b"x")
        assert (storage.is_ready(), storage.read_users(), storage.save_user(user)) == (False, None, False)

    def test_security_key_never_exported(self):
        storage = self.create_storage()

        for exported in [str(storage), storage.to_json()]:
            assert storage._storageKey not in exported
