"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.utils.files.encryptedFile import *
from tests.commons.commonClassTests_u import *

# secret keys only used by these tests
SECRET_KEY = "secret key of the tests, 32 characters or more"
OTHER_KEY = "other secret key of the tests, 32 characters or more"

class Test_encryptedFile_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFile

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
                analyze
                search_encrypted_format
                search_encrypted_informations
                search_content_informations
                search_file_informations
                read_content
                write_content
                update
    """

    coreClass = EncryptedFile

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.directory = FileTool.get_file_path(self.tempDir.name)
        self.samplePath = str(Path(self.directory) / "données été.sen")
        self.instance = EncryptedFile(filePath=self.samplePath, id=1, readOnly=False, description="testDescription", tags=["encryptedTag"], timeToLive=60, priority=2)
        assert self.instance.write_content(b"content", SECRET_KEY) == True

    def tearDown(self):
        self.tempDir.cleanup()

    def test_creation(self):
        assert self.instance.filePath == self.samplePath
        assert self.instance.fileExists == True
        assert self.instance.id == 1
        assert self.instance.encryptedIsAnalyzed == True

        # without the secret key, only the outside of the file is known
        otherInstance = EncryptedFile(self.samplePath)
        assert otherInstance.classType == otherInstance.className == "EncryptedFile"
        assert otherInstance.encryptedIsAnalyzed == False
        assert otherInstance.encryptedFormat == "SEN1"
        assert otherInstance.encryptedIsValid == True
        assert otherInstance.isConform == True

        with self.assertRaises(TypeError):
            EncryptedFile(filePath=123)
        with self.assertRaises(TypeError):
            EncryptedFile(includeChecksum="bad")

    def test_creation_without_file(self):
        for instance in (EncryptedFile(), EncryptedFile(str(Path(self.directory) / "missing.sen")), EncryptedFile(self.directory)):
            assert instance.isConform == True
            assert instance.fileExists == False
            assert instance.encryptedIsAnalyzed == False
            assert instance.encryptedFormat == ""
            assert instance.encryptedIsValid == False

    def test_readOnly_properties(self):
        for attrName in ["encryptedIsAnalyzed", "encryptedFormat", "encryptedIsValid"]:
            with self.assertRaises(PermissionError):
                setattr(self.instance, attrName, getattr(self.instance, attrName))

    def test_check_methods(self):
        assert self.instance.check_attributes_conformity() == True

        for attrName, badValue in [("encryptedIsAnalyzed", "bad"), ("encryptedFormat", 123), ("encryptedIsValid", "bad")]:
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
        otherInstance = EncryptedFile(readOnly=False)

        for key, badValue in [("encryptedIsAnalyzed", "bad"), ("encryptedFormat", 123), ("encryptedIsValid", "bad")]:
            with self.assertRaises(TypeError):
                otherInstance.restore_file_informations(informations | {key: badValue})
        with self.assertRaises(KeyError):
            otherInstance.restore_file_informations({})
        assert otherInstance.encryptedFormat == ""

        with mock.patch.object(File, "restore_file_informations", return_value=False):
            assert otherInstance.restore_file_informations(informations) == False
        assert otherInstance.restore_file_informations(informations) == True
        assert otherInstance.encryptedIsAnalyzed == True

    def test_to_dict_and_from_dict(self):
        exported = self.instance.to_dict()
        for attrName in ["encryptedIsAnalyzed", "encryptedFormat", "encryptedIsValid"]:
            assert exported[attrName] == getattr(self.instance, attrName)
        assert "checksum" not in self.instance.to_dict(excludeChecksum=True)

        rebuilt = EncryptedFile(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.instance
        assert rebuilt.from_dict(exported | {"encryptedFormat": "forged", "id": "bad"}) == False
        assert rebuilt == self.instance

        with mock.patch.object(File, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}

    def test__str__(self):
        for text in ["encryptedIsAnalyzed: True", "encryptedFormat: SEN1", "encryptedIsValid: True"]:
            assert text in str(self.instance)
        assert str(self.instance).count("filePath:") == 1

    def test_analyze(self):
        # the informations of the content are forgotten by a refresh, which has no secret key
        assert self.instance.refresh() == True
        assert self.instance.encryptedIsAnalyzed == False
        assert self.instance.encryptedIsValid == True

        for badKey in (OTHER_KEY, "too short", None):
            assert self.instance.analyze(badKey) == False
            assert self.instance.encryptedIsAnalyzed == False

        version = self.instance.instanceVersion
        assert self.instance.analyze(SECRET_KEY) == True
        assert self.instance.encryptedIsAnalyzed == True
        assert self.instance.instanceVersion == version + 1

        self.instance.lock()
        assert self.instance.analyze(SECRET_KEY) == False
        assert self.instance.encryptedIsAnalyzed == True
        assert EncryptedFile(readOnly=False).analyze(SECRET_KEY) == False

    def test_search_encrypted_format(self):
        for sample, awaitedFormat in [(b"SEN1", "SEN1"), (b"SEN1 and others", "SEN1"), (b"SEN2", ""), (b"SEN", ""), (b"", ""), ("SEN1", ""), (False, "")]:
            assert EncryptedFile.search_encrypted_format(sample) == awaitedFormat

    def test_search_informations(self):
        assert EncryptedFile.search_encrypted_informations(self.samplePath) == {"encryptedIsAnalyzed": False, "encryptedFormat": "SEN1", "encryptedIsValid": True}
        assert EncryptedFile.search_content_informations(self.samplePath, SECRET_KEY) == {"encryptedIsAnalyzed": True}
        assert EncryptedFile.search_content_informations(self.samplePath, OTHER_KEY) == {"encryptedIsAnalyzed": False}

        informations = EncryptedFile.search_file_informations(self.samplePath, False)
        assert informations["encryptedIsValid"] == True
        assert informations["fileChecksum"] == ""

        for content, awaitedFormat in [(b"SEN1 cut", "SEN1"), (b"text in clear, longer than the smallest encrypted file", ""), (b"", "")]:
            Path(self.samplePath).write_bytes(content)
            assert EncryptedFile.search_encrypted_informations(self.samplePath) == {"encryptedIsAnalyzed": False, "encryptedFormat": awaitedFormat, "encryptedIsValid": False}

    def test_read_content(self):
        assert self.instance.read_content(SECRET_KEY) == b"content"
        assert self.instance.read_content(OTHER_KEY) is False
        assert self.instance.read_content(OTHER_KEY, defaultValue=None) is None

        # a locked class can read
        self.instance.lock()
        assert self.instance.read_content(SECRET_KEY) == b"content"

    def test_write_content(self):
        for content in (b"", b"other content"):
            assert self.instance.write_content(content, SECRET_KEY) == True
            assert self.instance.read_content(SECRET_KEY) == content
            assert self.instance.encryptedIsAnalyzed == True
            assert self.instance.fileSize == Path(self.samplePath).stat().st_size

        for badContent, badKey in [("text", SECRET_KEY), (None, SECRET_KEY), (b"content", "too short"), (b"content", None)]:
            assert self.instance.write_content(badContent, badKey) == False
        self.instance.lock()
        assert self.instance.write_content(b"locked", SECRET_KEY) == False
        assert self.instance.read_content(SECRET_KEY) == b"other content"
        assert EncryptedFile(readOnly=False).write_content(b"content", SECRET_KEY) == False

    def test_update(self):
        assert self.instance.update({"encryptedFormat": "forged"}) == False
        assert self.instance.update({"filePath": str(Path(self.directory) / "missing.sen"), "description": "updated"}) == True
        assert self.instance.description == "updated"
        assert self.instance.encryptedIsAnalyzed == False
        assert self.instance.encryptedFormat == ""
