"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.utils.files.secretKeyFile import *
from tests.commons.commonClassTests_u import *

# secret keys only used by these tests
SECRET_KEY = "0123456789abcdef" * 4
OTHER_KEY = "fedcba9876543210" * 4

SECRET_KEY_ATTRIBUTES = ["secretKeyIsValid", "secretKeyFingerprint", "secretKeyFileIsProtected"]

class Test_secretKeyFile_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFile

            heritage:
                CommonClassTests_u

            test list:
                creation
                creation without file
                readOnly properties
                check of each attribute
                restore_file_informations
                to_dict, from_dict
                __str__
                search_secret_key_informations
                search_file_informations
                read_secret_key
                write_secret_key
                create_secret_key
                protect
                update
    """

    coreClass = SecretKeyFile

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.directory = FileTool.get_file_path(self.tempDir.name)
        self.samplePath = str(Path(self.directory) / "clé été.key")
        self.fingerprint = SecretKeyTool.get_secret_key_fingerprint(SECRET_KEY)
        self.instance = SecretKeyFile(filePath=self.samplePath, id=1, readOnly=False, description="testDescription", tags=["secretTag"], timeToLive=60, priority=2)
        assert self.instance.write_secret_key(SecretKey(secretKeyValue=SECRET_KEY)) == True

    def tearDown(self):
        self.tempDir.cleanup()

    def test_creation(self):
        assert self.instance.id == 1
        otherInstance = SecretKeyFile(self.samplePath)

        for instance in (self.instance, otherInstance):
            assert instance.filePath == self.samplePath
            assert instance.fileExists == True
            assert instance.fileSize == 64
            assert instance.fileChecksum == ""
            assert instance.secretKeyIsValid == True
            assert instance.secretKeyFingerprint == self.fingerprint
            assert instance.secretKeyFileIsProtected == True
            assert instance.isConform == True
        assert otherInstance.classType == otherInstance.className == "SecretKeyFile"

        with self.assertRaises(TypeError):
            SecretKeyFile(filePath=123)
        with self.assertRaises(TypeError):
            SecretKeyFile(includeChecksum="bad")

    def test_creation_without_file(self):
        for instance in (SecretKeyFile(), SecretKeyFile(str(Path(self.directory) / "missing.key")), SecretKeyFile(self.directory)):
            assert instance.isConform == True
            assert instance.fileExists == False
            assert (instance.secretKeyIsValid, instance.secretKeyFingerprint, instance.secretKeyFileIsProtected) == (False, "", False)

    def test_readOnly_properties(self):
        for attrName in SECRET_KEY_ATTRIBUTES:
            with self.assertRaises(PermissionError):
                setattr(self.instance, attrName, getattr(self.instance, attrName))

    def test_check_methods(self):
        assert self.instance.check_attributes_conformity() == True

        for attrName, badValue in zip(SECRET_KEY_ATTRIBUTES, ["bad", 123, "bad"]):
            validValue = getattr(self.instance, attrName)
            assert getattr(self.instance, f"check_{attrName}_conformity")() == True
            setattr(self.instance, f"_{attrName}", badValue)
            assert getattr(self.instance, f"check_{attrName}_conformity")() == False
            assert self.instance.check_attributes_conformity() == False
            assert self.instance.to_dict() == {}
            assert str(self.instance) == "class not conform"
            setattr(self.instance, f"_{attrName}", validValue)

        self.instance._fileSize = "bad"
        assert self.instance.check_attributes_conformity() == False

    def test_restore_file_informations(self):
        informations = self.instance.to_dict()
        otherInstance = SecretKeyFile(readOnly=False)

        for key, badValue in zip(SECRET_KEY_ATTRIBUTES, ["bad", 123, "bad"]):
            with self.assertRaises(TypeError):
                otherInstance.restore_file_informations(informations | {key: badValue})
        with self.assertRaises(KeyError):
            otherInstance.restore_file_informations({})
        assert otherInstance.secretKeyFingerprint == ""

        with mock.patch.object(File, "restore_file_informations", return_value=False):
            assert otherInstance.restore_file_informations(informations) == False
        assert otherInstance.restore_file_informations(informations) == True
        assert otherInstance.secretKeyFingerprint == self.fingerprint

    def test_to_dict_and_from_dict(self):
        exported = self.instance.to_dict()
        for attrName in SECRET_KEY_ATTRIBUTES:
            assert exported[attrName] == getattr(self.instance, attrName)
        assert "checksum" not in self.instance.to_dict(excludeChecksum=True)

        rebuilt = SecretKeyFile(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.instance
        assert rebuilt.from_dict(exported | {"secretKeyFingerprint": "forged", "id": "bad"}) == False
        assert rebuilt == self.instance

        with mock.patch.object(File, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}

    def test__str__(self):
        for text in ["secretKeyIsValid: True", f"secretKeyFingerprint: {self.fingerprint}", "secretKeyFileIsProtected: True"]:
            assert text in str(self.instance)
        assert str(self.instance).count("filePath:") == 1

    def test_search_informations(self):
        assert SecretKeyFile.search_secret_key_informations(self.samplePath) == {"secretKeyIsValid": True, "secretKeyFingerprint": self.fingerprint, "secretKeyFileIsProtected": True}

        # the checksum of the content is never computed, even if it is asked
        for includeChecksum in (True, False):
            informations = SecretKeyFile.search_file_informations(self.samplePath, includeChecksum)
            assert informations["fileChecksum"] == ""
            assert informations["secretKeyIsValid"] == True

        Path(self.samplePath).write_bytes(b"too short")
        assert SecretKeyFile.search_secret_key_informations(self.samplePath) == {"secretKeyIsValid": False, "secretKeyFingerprint": "", "secretKeyFileIsProtected": True}

    def test_read_secret_key(self):
        # a locked class can read
        for instance in (self.instance, SecretKeyFile(self.samplePath)):
            secretKey = instance.read_secret_key()
            assert isinstance(secretKey, SecretKey)
            assert secretKey.secretKeyValue == SECRET_KEY
            assert secretKey.secretKeyFingerprint == instance.secretKeyFingerprint

        Path(self.samplePath).write_bytes(b"too short")
        assert self.instance.read_secret_key() is False

        # without path, the common place is not used: the class only reads its own file
        assert SecretKeyFile().read_secret_key() is False

    def test_write_secret_key(self):
        otherKey = SecretKey(secretKeyValue=OTHER_KEY)
        assert self.instance.write_secret_key(otherKey) == False
        assert self.instance.secretKeyFingerprint == self.fingerprint
        assert self.instance.write_secret_key(otherKey, overwrite=True) == True
        assert self.instance.secretKeyFingerprint == otherKey.secretKeyFingerprint
        assert self.instance.read_secret_key().secretKeyValue == OTHER_KEY

        for badKey in (SecretKey(), SecretKey(secretKeyValue="too short"), SECRET_KEY, None):
            assert self.instance.write_secret_key(badKey, overwrite=True) == False
        self.instance.lock()
        assert self.instance.write_secret_key(SecretKey(secretKeyValue=SECRET_KEY), overwrite=True) == False
        assert self.instance.read_secret_key().secretKeyValue == OTHER_KEY
        assert SecretKeyFile(readOnly=False).write_secret_key(otherKey) == False

    def test_create_secret_key(self):
        assert self.instance.create_secret_key() == False
        assert self.instance.read_secret_key().secretKeyValue == SECRET_KEY
        assert self.instance.create_secret_key(overwrite=True) == True
        assert self.instance.secretKeyFingerprint not in ("", self.fingerprint)

        newInstance = SecretKeyFile(str(Path(self.directory) / "new.key"), readOnly=False)
        assert newInstance.create_secret_key() == True
        assert (newInstance.fileExists, newInstance.secretKeyIsValid, newInstance.secretKeyFileIsProtected) == (True, True, True)
        assert SecretKeyFile(str(Path(self.directory) / "locked.key")).create_secret_key() == False

    def test_protect(self):
        newPath = str(Path(self.directory) / "copy.key")
        FileTool.write_file(newPath, SECRET_KEY)
        copyFile = SecretKeyFile(newPath, readOnly=False)
        assert copyFile.protect() == True
        assert copyFile.secretKeyFileIsProtected == True

        with mock.patch.object(SecretKeyTool, "protect_secret_key_file", return_value=False):
            assert copyFile.protect() == False
        copyFile.lock()
        assert copyFile.protect() == False
        assert SecretKeyFile(readOnly=False).protect() == False

    def test_update(self):
        assert self.instance.update({"secretKeyFingerprint": "forged"}) == False
        assert self.instance.update({"filePath": str(Path(self.directory) / "missing.key"), "description": "updated"}) == True
        assert self.instance.description == "updated"
        assert self.instance.secretKeyFingerprint == ""
