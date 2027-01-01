"""extra import"""
from unittest import mock
import unittest

"""core imports"""
from classes.storages import encryptedElementStorage as storageModule
from classes.storages.encryptedElementStorage import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testStorages import *


class Test_encryptedElementStorage_u(StoragesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the EncryptedElementStorage

            heritage:
                StoragesTests
                CommonClassTests_u

            test list:
                creation
                get storage path
                open
                given key
                key not created
                bad content
                file used by another program
                lock
                lock of windows
    """

    coreClass = EncryptedElementStorage

    def setUp(self):
        StoragesTests.setUp(self)
        self.instance = self.create_storage(False)

    def test_creation(self):
        assert self.instance.isConform == True

        with self.assertRaises(TypeError):
            EncryptedElementStorage(storagePath=1)
        with self.assertRaises(TypeError):
            self.instance.storagePath = 1
        with self.assertRaises(PermissionError):
            EncryptedElementStorage().storagePath = ""
        with self.assertRaises(PermissionError):
            self.instance.storageIsOpen = True
        self.instance.storagePath = "other"
        assert self.instance.update({"storagePath": "a", "unknown": 1}) == self.instance.update({"storageName": "b"}) == True
        assert self.instance.update({}) == self.instance.update(1) == EncryptedElementStorage().update({"storagePath": "a"}) == False
        assert "storagePath: a" in str(self.instance) and "storageName: b" in str(self.instance)

        other = EncryptedElementStorage(readOnly=False)
        assert other.from_dict(self.instance.to_dict()) == True
        for badData in [1, {}, {**self.instance.to_dict(), "id": "bad"}]:
            assert other.from_dict(badData) == False
        assert EncryptedElementStorage().from_dict(self.instance.to_dict()) == False
        with mock.patch.object(ElementStorage, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}
        with mock.patch.object(ElementStorage, "from_dict", return_value=False):
            assert other.from_dict(self.instance.to_dict()) == False

        self.instance._storagePath = 1
        assert (self.instance.isConform, str(self.instance)) == (False, "class not conform")
        self.instance._id = "bad"
        assert self.instance.check_attributes_conformity() == False

    def test_get_storage_path(self):
        assert EncryptedElementStorage.get_storage_path("domiciles", "domiciles.sen") == os.path.join(os.path.expanduser("~"), ".senna", "domiciles", "domiciles.sen")

    def test_open(self):
        assert EncryptedElementStorage().open() == False
        assert self.instance.is_ready() == self.instance.storageIsOpen == False
        assert self.instance.write_data({"elements": []}) == False
        assert self.instance.open() == self.instance.open() == self.instance.storageIsOpen == True
        assert self.instance.save_element({"uuid": "a"}) == True
        assert self.instance.open("bad") == self.instance.open("k" * 64) == False
        assert self.instance.is_ready() == self.instance.storageIsOpen == False

        # the key is lost: a new one is never created for elements which exist
        keyPath = os.path.join(self.directory, "elements", "elements.key")
        os.rename(keyPath, keyPath + "2")
        assert self.create_storage(False).open() == False
        assert os.path.exists(keyPath) == False
        os.rename(keyPath + "2", keyPath)
        assert self.create_storage().read_elements() == [{"uuid": "a"}]

    def test_given_key(self):
        assert self.instance.open("k" * 64) == True
        assert self.instance.save_element({"uuid": "a"}) == True
        assert os.path.exists(os.path.join(self.directory, "elements", "elements.key")) == False

    def test_key_not_created(self):
        # another program uses the storage during too much time
        with mock.patch.object(self.instance, "lock_storage", return_value=None):
            assert self.instance.open() == False
        assert self.instance.open() == True

    def test_bad_content(self):
        assert self.instance.open("k" * 64) == True

        for content in [b"bad", b"[]", b"{}", b'{"elements": 1}', b'{"elements": [1]}', b'{"elements": [{"name": "a"}]}']:
            assert EncryptedFileTool.write_encrypted_file(self.instance.storagePath, content, "k" * 64) == True
            assert self.instance.read_data() is None

        assert self.instance.write_data({"elements": [b"bytes"]}) == False

    def test_file_used_by_another_program(self):
        # Windows refuses to replace a file while another program reads it: the storage tries again
        assert self.instance.open() == True
        writeMethod = EncryptedFileTool.write_encrypted_file
        refusals = [False, False]

        def write(*values):
            return refusals.pop() if refusals != [] else writeMethod(*values)

        with mock.patch.object(EncryptedFileTool, "write_encrypted_file", side_effect=write) as method:
            assert self.instance.save_element({"uuid": "a"}) == True
        assert method.call_count == 3
        assert self.instance.read_elements() == [{"uuid": "a"}]

    def test_lock(self):
        assert self.instance.open() == True
        lockFile = self.instance.lock_storage()
        other = self.create_storage()

        # another program changes the elements
        with mock.patch.object(storageModule, "STORAGE_LOCK_TIMEOUT", 0.1):
            assert other.save_element({"uuid": "a"}) == False
        lockFile.close()
        assert other.save_element({"uuid": "a"}) == True

        self.instance.storagePath = os.path.join(self.directory, "unknown", "elements.sen")
        assert self.instance.lock_storage() is None

    def test_lock_of_windows(self):
        msvcrt = mock.Mock(LK_NBLCK=2)

        with mock.patch.dict("sys.modules", {"msvcrt": msvcrt}), mock.patch.object(storageModule.platform, "system", return_value="Windows"), open(os.path.join(self.directory, "lock"), "a+b") as openedFile:
            assert EncryptedElementStorage.lock_file(openedFile) == True
            msvcrt.locking.assert_called_once_with(openedFile.fileno(), 2, 1)
            msvcrt.locking.side_effect = OSError
            assert EncryptedElementStorage.lock_file(openedFile) == False

    def test_data_version(self):
        assert self.instance.get_data_version() is None
        assert self.instance.open() == self.instance.save_element({"uuid": "a"}) == True
        version = self.instance.get_data_version()
        assert (type(version), self.instance.read_elements(), self.instance.get_data_version()) == (str, [{"uuid": "a"}], version)
        assert self.instance.save_element({"uuid": "b"}) == True
        assert self.instance.get_data_version() != version
