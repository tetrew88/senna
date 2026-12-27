"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.tools.fileTools.encryptedFileTool import *
from tests.commons.commonToolTests_s import *

# secret keys only used by these tests
SECRET_KEY = "secret key of the tests, 32 characters or more"
OTHER_KEY = "other secret key of the tests, 32 characters or more"

class Test_encryptedFileTool_s(CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileTool

            heritage:
                CommonToolTests_s

            test scenarios:
                1. The content and the secret key are never written in clear
                2. A modified file is refused
                3. The same content gives two different files
                4. A failed writing keeps the previous file
                5. The secret key is not kept by the tool
    """

    coreClass = EncryptedFileTool

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.samplePath = str(Path(self.tempDir.name) / "secret.sen")
        self.lockedTool = EncryptedFileTool(toolConfig={"safeMode": True}, readOnly=True)

    def tearDown(self):
        self.tempDir.cleanup()

    def test_security_content_never_written_in_clear(self):
        writtenContents = []
        realWrite = Path.write_bytes

        def spy_write(path, content):
            writtenContents.append(content)
            return realWrite(path, content)

        # the temporary files are watched too
        with mock.patch.object(Path, "write_bytes", spy_write):
            assert EncryptedFileTool.write_encrypted_file(self.samplePath, b"top secret value", SECRET_KEY) == True

        assert len(writtenContents) > 0
        for content in (*writtenContents, Path(self.samplePath).read_bytes()):
            assert b"top secret value" not in content
            assert SECRET_KEY.encode(BYTES_ENCODING) not in content

    def test_security_modified_file(self):
        assert EncryptedFileTool.write_encrypted_file(self.samplePath, b"content", SECRET_KEY) == True
        encryptedContent = Path(self.samplePath).read_bytes()

        # each byte of the file is protected
        for position in range(len(encryptedContent)):
            modifiedContent = bytearray(encryptedContent)
            modifiedContent[position] ^= 1
            Path(self.samplePath).write_bytes(bytes(modifiedContent))
            assert EncryptedFileTool.read_encrypted_file(self.samplePath, SECRET_KEY) is False

        for modifiedContent in (encryptedContent[:-1], encryptedContent + b"\n", encryptedContent * 2, b"\xef\xbb\xbf" + encryptedContent):
            Path(self.samplePath).write_bytes(modifiedContent)
            assert EncryptedFileTool.read_encrypted_file(self.samplePath, SECRET_KEY) is False

    def test_security_same_content_gives_different_files(self):
        files = set()
        for number in range(20):
            assert EncryptedFileTool.write_encrypted_file(self.samplePath, b"content", SECRET_KEY) == True
            files.add(Path(self.samplePath).read_bytes())
        assert len(files) == 20

    def test_security_failed_writing_keeps_the_previous_file(self):
        assert EncryptedFileTool.write_encrypted_file(self.samplePath, b"first", SECRET_KEY) == True

        with mock.patch.object(Path, "write_bytes", side_effect=OSError("disk full")):
            assert EncryptedFileTool.write_encrypted_file(self.samplePath, b"second", SECRET_KEY) == False
        with mock.patch.object(EncryptionTool, "encrypt_data", return_value=b""):
            assert EncryptedFileTool.write_encrypted_file(self.samplePath, b"second", SECRET_KEY) == False

        assert EncryptedFileTool.read_encrypted_file(self.samplePath, SECRET_KEY) == b"first"
        assert [path.name for path in Path(self.tempDir.name).iterdir()] == ["secret.sen"]

    def test_security_secret_key_not_kept(self):
        tool = EncryptedFileTool(readOnly=False)
        assert tool.write_encrypted_file(self.samplePath, b"content", SECRET_KEY) == True
        assert tool.read_encrypted_file(self.samplePath, SECRET_KEY) == b"content"
        for exported in (str(tool), tool.to_json(), str(tool.__dict__)):
            assert SECRET_KEY not in exported
