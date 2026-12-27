"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.utils.files.logFiles.encryptedLogFile import *

# secret keys only used by these tests
SECRET_KEY = "secret key of the tests, 32 characters or more"
OTHER_KEY = "other secret key of the tests, 32 characters or more"

class Test_encryptedLogFile_f(unittest.TestCase):
    """
        functional testing class of the EncryptedLogFile

            test scenarios:
                1. Log followed, then rotated
                2. Serialization pipeline & clone
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.samplePath = str(Path(FileTool.get_file_path(self.tempDir.name)) / "journal été.log")

    def tearDown(self):
        self.tempDir.cleanup()

    def test_scenario_follow_and_rotate(self):
        logFile = EncryptedLogFile(self.samplePath, readOnly=False)
        for number in range(3):
            assert logFile.append_log_entry(f"démarrage {number}", SECRET_KEY) == True
        assert logFile.analyze(SECRET_KEY) == True
        assert logFile.logEntryCount == 3

        assert EncryptedLogFileTool.rotate_log_file(self.samplePath) == True
        assert logFile.analyze(SECRET_KEY) == False
        assert logFile.fileExists == False

        assert logFile.append_log_entry("après la rotation", SECRET_KEY) == True
        assert logFile.analyze(SECRET_KEY) == True
        assert logFile.logEntryCount == 1

        archive = EncryptedLogFile(EncryptedLogFileTool.get_log_archives(self.samplePath)[0])
        assert len(archive.read_log_entries(SECRET_KEY)) == 3

    def test_scenario_serialization_pipeline(self):
        sourceFile = EncryptedLogFile(self.samplePath, readOnly=False)
        assert sourceFile.append_log_entry("message", SECRET_KEY) == True
        assert sourceFile.analyze(SECRET_KEY) == True

        for rebuilt in (EncryptedLogFile.__init_from_dict__(sourceFile.to_dict()), EncryptedLogFile.__init_from_json__(sourceFile.to_json()), EncryptedLogFile.__init_from_bytes__(sourceFile.to_bytes())):
            assert rebuilt == sourceFile
            assert rebuilt.checksum == sourceFile.checksum
            assert rebuilt.encryptedIsAnalyzed == True

        # the clone knows the path, not the secret key
        cloneFile = sourceFile.clone()
        assert cloneFile.uuid != sourceFile.uuid
        assert cloneFile.read_content(SECRET_KEY) == sourceFile.read_content(SECRET_KEY)
