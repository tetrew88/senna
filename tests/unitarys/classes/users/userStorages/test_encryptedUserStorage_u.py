"""extra import"""
from unittest import mock
import unittest

"""core imports"""
from classes.users.userStorages import encryptedUserStorage as storageModule
from classes.users.userStorages.encryptedUserStorage import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testUsers import *

class Test_encryptedUserStorage_u(UsersTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the EncryptedUserStorage

            heritage:
                UsersTests
                CommonClassTests_u

            test list:
                creation
                get users path
                open
                given key
                bad content
                file used by another program
                lock
                lock of windows
    """

    coreClass = EncryptedUserStorage

    def setUp(self):
        UsersTests.setUp(self)
        self.instance = self.create_storage(False)

    def test_creation(self):
        assert self.instance.isConform == True

        with self.assertRaises(TypeError):
            EncryptedUserStorage(storagePath=1)
        with self.assertRaises(TypeError):
            self.instance.storagePath = 1
        with self.assertRaises(PermissionError):
            EncryptedUserStorage().storagePath = ""
        self.instance.storagePath = "other"
        assert self.instance.update({"storagePath": "a"}) == self.instance.update({"id": 2}) == True
        assert self.instance.update({}) == self.instance.update(1) == EncryptedUserStorage().update({"storagePath": "a"}) == False
        assert "storagePath: a" in str(self.instance)

        other = EncryptedUserStorage(readOnly=False)
        assert other.from_dict(self.instance.to_dict()) == True
        for badData in [1, {}, {**self.instance.to_dict(), "id": "bad"}]:
            assert other.from_dict(badData) == False
        assert EncryptedUserStorage().from_dict(self.instance.to_dict()) == False
        with mock.patch.object(UserStorage, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}
        with mock.patch.object(UserStorage, "from_dict", return_value=False):
            assert other.from_dict(self.instance.to_dict()) == False

        self.instance._storagePath = 1
        assert (self.instance.isConform, str(self.instance)) == (False, "class not conform")
        self.instance._id = "bad"
        assert self.instance.check_attributes_conformity() == False

    def test_get_users_path(self):
        assert EncryptedUserStorage.get_users_path() == os.path.join(os.path.expanduser("~"), ".senna", "users", "users.sen")

    def test_open(self):
        assert EncryptedUserStorage().open() == False
        assert self.instance.is_ready() == False
        assert self.instance.write_data({"users": [], "sessions": []}) == False
        assert self.instance.open() == self.instance.open() == True
        assert self.instance.save_user(User(userName="tetrew")) == True
        assert self.instance.open("bad") == self.instance.open("k" * 64) == False
        assert self.instance.is_ready() == False

        # the key is lost: a new one is never created for accounts which exist
        keyPath = os.path.join(self.directory, "users", USERS_KEY_FILE_NAME)
        os.rename(keyPath, keyPath + "2")
        assert self.create_storage(False).open() == False
        assert os.path.exists(keyPath) == False
        os.rename(keyPath + "2", keyPath)
        assert self.create_storage().read_users()[0].userName == "tetrew"

    def test_given_key(self):
        assert self.instance.open("k" * 64) == True
        assert self.instance.save_user(User(userName="tetrew")) == True
        assert os.listdir(os.path.join(self.directory, "users")).count(USERS_KEY_FILE_NAME) == 0

    def test_bad_content(self):
        assert self.instance.open("k" * 64) == True

        for content in [b"bad", b"[]", b"{}", b'{"users": 1, "sessions": []}', b'{"users": [1], "sessions": []}']:
            assert EncryptedFileTool.write_encrypted_file(self.instance.storagePath, content, "k" * 64) == True
            assert self.instance.read_data() is None

        assert self.instance.write_data({"users": [b"bytes"]}) == False

    def test_file_used_by_another_program(self):
        # Windows refuses to replace a file while another program reads it: the storage tries again
        assert self.instance.open() == True
        writeMethod = EncryptedFileTool.write_encrypted_file
        refusals = [False, False]

        def write(*values):
            return refusals.pop() if refusals != [] else writeMethod(*values)

        with mock.patch.object(EncryptedFileTool, "write_encrypted_file", side_effect=write) as method:
            assert self.instance.save_user(User(userName="lea")) == True
        assert method.call_count == 3
        assert self.instance.read_users()[0].userName == "lea"

    def test_lock(self):
        assert self.instance.open() == True
        lockFile = self.instance.lock_storage()

        # another program changes the accounts
        with mock.patch.object(storageModule, "USERS_LOCK_TIMEOUT", 0.1):
            assert self.create_storage().save_user(User(userName="lea")) == False
        lockFile.close()
        assert self.create_storage().save_user(User(userName="lea")) == True

        self.instance.storagePath = os.path.join(self.directory, "unknown", "users.sen")
        assert self.instance.lock_storage() is None

    def test_lock_of_windows(self):
        msvcrt = mock.Mock(LK_NBLCK=2)

        with mock.patch.dict("sys.modules", {"msvcrt": msvcrt}), mock.patch.object(storageModule.platform, "system", return_value="Windows"), open(os.path.join(self.directory, "lock"), "a+b") as openedFile:
            assert EncryptedUserStorage.lock_file(openedFile) == True
            msvcrt.locking.assert_called_once_with(openedFile.fileno(), 2, 1)
            msvcrt.locking.side_effect = OSError
            assert EncryptedUserStorage.lock_file(openedFile) == False
