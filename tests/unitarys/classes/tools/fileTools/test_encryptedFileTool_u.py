"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.tools.fileTools.encryptedFileTool import *
from tests.commons.commonClassTests_u import *

# secret keys only used by these tests
SECRET_KEY = "secret key of the tests, 32 characters or more"
OTHER_KEY = "other secret key of the tests, 32 characters or more"

class Test_encryptedFileTool_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileTool

            heritage:
                CommonClassTests_u

            test list:
                class conformity
                creation
                is_encrypted_file
                read_encrypted_file
                write_encrypted_file
    """

    coreClass = EncryptedFileTool

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.samplePath = str(Path(self.tempDir.name) / "données été.sen")
        self.instance = EncryptedFileTool(id=1, toolId=10, toolConfig={"chunkSize": 8192}, readOnly=False, description="testDescription", tags=["encryptedTag"], timeToLive=60, priority=2)

    def tearDown(self):
        self.tempDir.cleanup()

    def test_class_conformity(self):
        for mother in (EncryptedFileTool, FileTool, Tool, MainClass):
            assert isinstance(self.instance, mother)
        assert self.instance.isConform == True

    def test_creation(self):
        defaultTool = EncryptedFileTool()
        assert defaultTool.toolId == 7
        assert defaultTool.toolType == "encryptedFileTool"
        assert defaultTool.toolName == "EncryptedFileTool"
        assert defaultTool.classType == "EncryptedFileTool"
        assert defaultTool.className == "EncryptedFileTool"
        assert defaultTool.isConform == True

        with self.assertRaises(TypeError):
            EncryptedFileTool(toolId="bad_int")

    def test_is_encrypted_file(self):
        assert EncryptedFileTool.write_encrypted_file(self.samplePath, b"", SECRET_KEY) == True
        assert EncryptedFileTool.is_encrypted_file(self.samplePath) == True

        encryptedContent = BytesFileTool.read_bytes_file(self.samplePath)
        for content in (b"", b"SEN1", encryptedContent[:-1], b"text in clear, longer than the smallest encrypted file"):
            BytesFileTool.write_bytes_file(self.samplePath, content)
            assert EncryptedFileTool.is_encrypted_file(self.samplePath) == False

        for badPath in (self.tempDir.name, str(Path(self.tempDir.name) / "missing.sen"), "", 123, None):
            assert EncryptedFileTool.is_encrypted_file(badPath) == False

        with mock.patch.object(Path, "open", side_effect=PermissionError("denied")):
            assert EncryptedFileTool.is_encrypted_file(self.samplePath) == False

    def test_write_and_read_encrypted_file(self):
        for content in (b"", b"content", bytes(range(256)) * 100, "été".encode(BYTES_ENCODING)):
            assert EncryptedFileTool.write_encrypted_file(self.samplePath, content, SECRET_KEY) == True
            assert EncryptedFileTool.read_encrypted_file(self.samplePath, SECRET_KEY) == content
            assert BytesFileTool.read_bytes_file(self.samplePath).startswith(ENCRYPTION_MARK)

    def test_write_encrypted_file_failure(self):
        assert EncryptedFileTool.write_encrypted_file(self.samplePath, b"first", SECRET_KEY) == True

        for badContent in ("text", None, 123, ["content"]):
            assert EncryptedFileTool.write_encrypted_file(self.samplePath, badContent, SECRET_KEY) == False
        for badKey in ("too short", "", None, 123, b"secret key in bytes, 32 characters or more"):
            assert EncryptedFileTool.write_encrypted_file(self.samplePath, b"second", badKey) == False
        for badPath in ("", "   ", 123, None, str(Path(self.tempDir.name) / "missing" / "file.sen")):
            assert EncryptedFileTool.write_encrypted_file(badPath, b"second", SECRET_KEY) == False
        assert EncryptedFileTool.write_encrypted_file(self.samplePath, b"second", SECRET_KEY, overwrite=False) == False

        assert EncryptedFileTool.read_encrypted_file(self.samplePath, SECRET_KEY) == b"first"

    def test_read_encrypted_file_failure(self):
        assert EncryptedFileTool.read_encrypted_file(self.samplePath, SECRET_KEY) is False
        assert EncryptedFileTool.read_encrypted_file(self.samplePath, SECRET_KEY, defaultValue=None) is None

        assert EncryptedFileTool.write_encrypted_file(self.samplePath, b"content", SECRET_KEY) == True
        for badKey in (OTHER_KEY, "too short", None):
            assert EncryptedFileTool.read_encrypted_file(self.samplePath, badKey) is False

        BytesFileTool.write_bytes_file(self.samplePath, b"text in clear")
        assert EncryptedFileTool.read_encrypted_file(self.samplePath, SECRET_KEY, defaultValue="failure") == "failure"
