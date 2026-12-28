"""extra import"""
import shutil
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.utils.files.encryptedFile import EncryptedFile
from classes.utils.files.secretKeyFile import *

class Test_secretKeyFile_f(unittest.TestCase):
    """
        functional testing class of the SecretKeyFile

            test scenarios:
                1. First start of a program, then the next ones
                2. Secret key copied on another computer
                3. Follow of a secret key file on the disk
                4. Serialization pipeline & clone
                5. Secret key used by an encrypted file
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.directory = Path(FileTool.get_file_path(self.tempDir.name))
        self.samplePath = str(self.directory / ".senna" / "secret.key")

    def tearDown(self):
        self.tempDir.cleanup()

    def test_scenario_start_of_a_program(self):
        fingerprints = set()

        for start in range(3):
            secretKeyFile = SecretKeyFile(self.samplePath, readOnly=False)
            assert secretKeyFile.fileExists == (start > 0)

            if secretKeyFile.fileExists == False:
                assert secretKeyFile.create_secret_key() == True
            fingerprints.add(secretKeyFile.read_secret_key().secretKeyFingerprint)
        assert len(fingerprints) == 1

    def test_scenario_copy_on_another_computer(self):
        firstFile = SecretKeyFile(self.samplePath, readOnly=False)
        assert firstFile.create_secret_key() == True

        copyPath = str(self.directory / "copy.key")
        shutil.copyfile(self.samplePath, copyPath)
        copyFile = SecretKeyFile(copyPath, readOnly=False)
        assert copyFile.protect() == True
        assert copyFile.secretKeyFingerprint == firstFile.secretKeyFingerprint
        assert copyFile.read_secret_key().is_same_secret_key(firstFile.read_secret_key()) == True

    def test_scenario_follow_secret_key_file(self):
        secretKeyFile = SecretKeyFile(self.samplePath, readOnly=False)
        assert secretKeyFile.create_secret_key() == True

        # damaged file
        assert FileTool.write_file(self.samplePath, "damaged") == True
        assert secretKeyFile.refresh() == True
        assert (secretKeyFile.fileExists, secretKeyFile.secretKeyIsValid) == (True, False)

        assert FileTool.delete_file(self.samplePath) == True
        assert secretKeyFile.refresh() == True
        assert (secretKeyFile.fileExists, secretKeyFile.secretKeyFileIsProtected) == (False, False)
        assert secretKeyFile.isConform == True

    def test_scenario_serialization_pipeline(self):
        sourceFile = SecretKeyFile(self.samplePath, readOnly=False)
        assert sourceFile.create_secret_key() == True

        for rebuilt in (SecretKeyFile.__init_from_dict__(sourceFile.to_dict()), SecretKeyFile.__init_from_json__(sourceFile.to_json()), SecretKeyFile.__init_from_bytes__(sourceFile.to_bytes())):
            assert rebuilt == sourceFile
            assert rebuilt.checksum == sourceFile.checksum
            assert rebuilt.secretKeyFingerprint == sourceFile.secretKeyFingerprint

        cloneFile = sourceFile.clone()
        assert cloneFile.uuid != sourceFile.uuid
        assert cloneFile.read_secret_key().secretKeyValue == sourceFile.read_secret_key().secretKeyValue

    def test_scenario_encrypted_file(self):
        assert SecretKeyFile(self.samplePath, readOnly=False).create_secret_key() == True
        encryptedPath = str(self.directory / "code.sen")

        writerKey = SecretKeyFile(self.samplePath).read_secret_key()
        assert EncryptedFile(encryptedPath, readOnly=False).write_content(b"code of the door", writerKey.secretKeyValue) == True

        readerKey = SecretKeyFile(self.samplePath).read_secret_key()
        assert EncryptedFile(encryptedPath).read_content(readerKey.secretKeyValue) == b"code of the door"
