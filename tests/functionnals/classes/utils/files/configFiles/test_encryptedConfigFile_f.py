"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.utils.files.configFiles.encryptedConfigFile import *

# secret keys only used by these tests
SECRET_KEY = "secret key of the tests, 32 characters or more"
OTHER_KEY = "other secret key of the tests, 32 characters or more"

class Test_encryptedConfigFile_f(unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFile

            test scenarios:
                1. Config created, completed and read again after a restart
                2. Serialization pipeline & clone
                3. Config in clear converted to an encrypted config
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.samplePath = str(Path(FileTool.get_file_path(self.tempDir.name)) / "réglages été.sen")

    def tearDown(self):
        self.tempDir.cleanup()

    def test_scenario_config_life(self):
        configFile = EncryptedConfigFile(self.samplePath, configRequiredKeys=["name", "password"], readOnly=False)
        assert configFile.write_config({"name": "senna"}, SECRET_KEY) == True
        assert configFile.configMissingKeys == ["password"]

        config = configFile.read_config(SECRET_KEY)
        config["password"] = "été 1234"
        assert configFile.write_config(config, SECRET_KEY) == True
        assert configFile.configIsComplete == True

        # the program restarts
        restartedFile = EncryptedConfigFile(self.samplePath, configRequiredKeys=["name", "password"], readOnly=False)
        assert restartedFile.configIsComplete == False
        assert restartedFile.analyze(SECRET_KEY) == True
        assert restartedFile.configIsComplete == True
        assert restartedFile.read_config(SECRET_KEY)["password"] == "été 1234"

    def test_scenario_config_in_clear_converted(self):
        clearPath = str(Path(self.tempDir.name) / "config.json")
        assert JsonFileTool.write_json_file(clearPath, {"password": "1234"}) == True

        configFile = EncryptedConfigFile(self.samplePath, readOnly=False)
        assert configFile.write_config(JsonFileTool.read_json_file(clearPath), SECRET_KEY) == True
        assert configFile.read_config(SECRET_KEY) == {"password": "1234"}

    def test_scenario_serialization_pipeline(self):
        sourceFile = EncryptedConfigFile(self.samplePath, readOnly=False)
        assert sourceFile.write_config({"name": "senna"}, SECRET_KEY) == True

        for rebuilt in (EncryptedConfigFile.__init_from_dict__(sourceFile.to_dict()), EncryptedConfigFile.__init_from_json__(sourceFile.to_json()), EncryptedConfigFile.__init_from_bytes__(sourceFile.to_bytes())):
            assert rebuilt == sourceFile
            assert rebuilt.checksum == sourceFile.checksum
            assert rebuilt.encryptedIsAnalyzed == True

        # the clone knows the path, not the secret key
        cloneFile = sourceFile.clone()
        assert cloneFile.uuid != sourceFile.uuid
        assert cloneFile.read_content(SECRET_KEY) == sourceFile.read_content(SECRET_KEY)
