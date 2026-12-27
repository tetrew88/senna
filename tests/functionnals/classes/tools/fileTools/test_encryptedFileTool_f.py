"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.tools.fileTools.encryptedFileTool import *
from tests.commons.commonToolTests_f import *

# secret keys only used by these tests
SECRET_KEY = "secret key of the tests, 32 characters or more"
OTHER_KEY = "other secret key of the tests, 32 characters or more"

class Test_encryptedFileTool_f(CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileTool

            heritage:
                CommonToolTests_f

            test scenarios:
                1. Life of an encrypted file (write, copy, replace, delete)
                2. Transfer: the file is read on another computer with the same secret key
                3. Tool saved in an encrypted file and loaded from it
    """

    coreClass = EncryptedFileTool

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.samplePath = str(Path(self.tempDir.name) / "données été.sen")
        self.baseData = {"id": 3101, "toolId": 103, "toolVersion": "1.0.0", "readOnly": False, "tags": ["tool", "encrypted"], "timeToLive": 300}

    def tearDown(self):
        self.tempDir.cleanup()

    def test_scenario_encrypted_file_life(self):
        copyPath = str(Path(self.tempDir.name) / "copie.sen")

        assert EncryptedFileTool.write_encrypted_file(self.samplePath, b"first", SECRET_KEY) == True
        assert EncryptedFileTool.copy_file(self.samplePath, copyPath) == True
        assert EncryptedFileTool.write_encrypted_file(self.samplePath, b"second", SECRET_KEY) == True

        # the copy is independent
        assert EncryptedFileTool.read_encrypted_file(copyPath, SECRET_KEY) == b"first"
        assert EncryptedFileTool.read_encrypted_file(self.samplePath, SECRET_KEY) == b"second"

        assert EncryptedFileTool.delete_file(self.samplePath) == True
        assert EncryptedFileTool.read_encrypted_file(self.samplePath, SECRET_KEY) is False

    def test_scenario_transfer(self):
        receivedPath = str(Path(self.tempDir.name) / "received.sen")
        assert EncryptedFileTool.write_encrypted_file(self.samplePath, b"content", SECRET_KEY) == True
        assert BytesFileTool.write_bytes_file(receivedPath, BytesFileTool.read_bytes_file(self.samplePath)) == True
        assert EncryptedFileTool.read_encrypted_file(receivedPath, SECRET_KEY) == b"content"

    def test_scenario_tool_saved_in_an_encrypted_file(self):
        tool = EncryptedFileTool(**self.baseData)
        assert EncryptedFileTool.write_encrypted_file(self.samplePath, tool.to_bytes(), SECRET_KEY) == True
        assert EncryptedFileTool.__init_from_bytes__(EncryptedFileTool.read_encrypted_file(self.samplePath, SECRET_KEY)) == tool
