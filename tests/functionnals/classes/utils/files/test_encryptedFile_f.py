"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.utils.files.encryptedFile import *

# secret keys only used by these tests
SECRET_KEY = "secret key of the tests, 32 characters or more"
OTHER_KEY = "other secret key of the tests, 32 characters or more"

class Test_encryptedFile_f(unittest.TestCase):
    """
        functional testing class of the EncryptedFile

            test scenarios:
                1. Follow of an encrypted file on the disk
                2. Serialization pipeline & clone
                3. Two programs with the same secret key
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.samplePath = str(Path(FileTool.get_file_path(self.tempDir.name)) / "données été.sen")

    def tearDown(self):
        self.tempDir.cleanup()

    def test_scenario_follow_encrypted_file(self):
        encryptedFile = EncryptedFile(self.samplePath, readOnly=False)
        assert encryptedFile.fileExists == False

        assert encryptedFile.write_content("été".encode(BYTES_ENCODING), SECRET_KEY) == True
        assert encryptedFile.fileExists == True
        assert encryptedFile.encryptedIsAnalyzed == True

        # the file is replaced by a file in clear
        assert FileTool.write_file(self.samplePath, "in clear") == True
        assert encryptedFile.analyze(SECRET_KEY) == False
        assert encryptedFile.encryptedFormat == ""

        assert FileTool.delete_file(self.samplePath) == True
        assert encryptedFile.analyze(SECRET_KEY) == False
        assert encryptedFile.fileExists == False
        assert encryptedFile.isConform == True

    def test_scenario_two_programs(self):
        writer = EncryptedFile(self.samplePath, readOnly=False)
        reader = EncryptedFile(self.samplePath)
        for content in (b"first", b"second"):
            assert writer.write_content(content, SECRET_KEY) == True
            assert reader.read_content(SECRET_KEY) == content

    def test_scenario_serialization_pipeline(self):
        sourceFile = EncryptedFile(self.samplePath, readOnly=False)
        assert sourceFile.write_content(b"content", SECRET_KEY) == True

        for rebuilt in (EncryptedFile.__init_from_dict__(sourceFile.to_dict()), EncryptedFile.__init_from_json__(sourceFile.to_json()), EncryptedFile.__init_from_bytes__(sourceFile.to_bytes())):
            assert rebuilt == sourceFile
            assert rebuilt.checksum == sourceFile.checksum
            assert rebuilt.encryptedIsAnalyzed == True

        # the clone knows the path, not the secret key
        cloneFile = sourceFile.clone()
        assert cloneFile.uuid != sourceFile.uuid
        assert cloneFile.read_content(SECRET_KEY) == sourceFile.read_content(SECRET_KEY)
