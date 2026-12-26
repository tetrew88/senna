"""extra import"""
import tempfile
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.utils.files.configFiles.configFile import *

class Test_configFile_f(unittest.TestCase):
    """
        functional testing class of the ConfigFile

            test scenarios:
                1. Follow of a config file on the disk (creation, completion, corruption, repair, deletion)
                2. Same config in each format
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.directory = FileTool.get_file_path(self.tempDir.name)
        self.settingsPath = str(Path(self.directory) / "réglages été.ini")

    def tearDown(self):
        self.tempDir.cleanup()

    def test_scenario_follow_config_file(self):
        configFile = ConfigFile(self.settingsPath, configRequiredKeys=["base", "thème"], readOnly=False)
        assert configFile.fileExists == False
        assert configFile.configIsValid == False
        assert configFile.configMissingKeys == ["base", "thème"]

        assert FileTool.write_file(configFile.filePath, "[thème]\ncouleur = sombre\n") == True
        assert configFile.refresh() == True
        assert configFile.configIsValid == True
        assert configFile.configMissingKeys == ["base"]
        assert configFile.configIsComplete == False

        assert FileTool.append_file(configFile.filePath, "[base]\r\nport = 1\r\n") == True
        assert configFile.refresh() == True
        assert configFile.configKeys == ["thème", "base"]
        assert configFile.configIsComplete == True

        assert FileTool.append_file(configFile.filePath, "[base]\n") == True
        assert configFile.refresh() == True
        assert configFile.fileExists == True
        assert configFile.configIsValid == False
        assert configFile.configIsComplete == False

        assert FileTool.write_file(configFile.filePath, "[base]\n[thème]\n") == True
        assert configFile.refresh() == True
        assert configFile.configIsComplete == True

        assert FileTool.delete_file(configFile.filePath) == True
        assert configFile.refresh() == True
        assert configFile.fileExists == False
        assert configFile.configIsComplete == False
        assert configFile.configFormat == "ini"
        assert configFile.isConform == True

    def test_scenario_same_config_in_each_format(self):
        for fileName, content, configFormat in [
            ("senna.json", '{"base": {"port": 1}, "langue": {"code": "fr"}}', "json"),
            ("senna.ini", "[base]\nport = 1\n[langue]\ncode = fr\n", "ini"),
            ("senna.toml", '[base]\nport = 1\n[langue]\ncode = "fr"\n', "toml"),
            (".env.production", "base=1\nlangue=fr\n", "env")
        ]:
            filePath = str(Path(self.directory) / fileName)
            FileTool.write_file(filePath, content)
            configFile = ConfigFile(filePath, configRequiredKeys=["langue"])

            assert configFile.configFormat == configFormat
            assert configFile.configIsValid == True
            assert configFile.configKeys == ["base", "langue"]
            assert configFile.configIsComplete == True

        # yaml is recognized but python has no reader for it
        yamlPath = str(Path(self.directory) / "senna.yaml")
        FileTool.write_file(yamlPath, "base: 1\n")
        assert ConfigFile(yamlPath).configFormat == "yaml"
        assert ConfigFile(yamlPath).configIsValid == False

    def test_scenario_serialization_pipeline(self):
        FileTool.write_file(self.settingsPath, "[thème]\n[langue]\n")
        sourceFile = ConfigFile(self.settingsPath, configRequiredKeys=["langue"], readOnly=False, tags=["settings"])

        exportedBytes = sourceFile.to_bytes()

        for reconstructed in (ConfigFile.__init_from_dict__(sourceFile.to_dict()), ConfigFile.__init_from_json__(sourceFile.to_json()), ConfigFile.__init_from_bytes__(exportedBytes)):
            assert isinstance(reconstructed, ConfigFile)
            assert reconstructed == sourceFile
            assert reconstructed.checksum == sourceFile.checksum
            assert reconstructed.configKeys == ["thème", "langue"]
            assert reconstructed.configIsComplete == True

        targetFile = ConfigFile(readOnly=False)
        assert targetFile.from_bytes(exportedBytes) == True
        assert targetFile == sourceFile

    def test_scenario_clone_and_diff_tracking(self):
        FileTool.write_file(self.settingsPath, "[langue]\n")

        with freeze_time("2026-01-01 09:00:00"):
            original = ConfigFile(self.settingsPath, configRequiredKeys=["thème"], readOnly=False)
            cloneFile = original.clone()
            assert isinstance(cloneFile, ConfigFile)
            assert cloneFile != original

            cloneFile._uuid = original.uuid
            assert cloneFile == original
            assert original.diff(cloneFile) == {}

        FileTool.append_file(self.settingsPath, "[thème]\n")
        assert cloneFile.refresh() == True
        differences = original.diff(cloneFile)
        assert differences["configKeys"] == {"old": ["langue"], "new": ["langue", "thème"]}
        assert differences["configMissingKeys"] == {"old": ["thème"], "new": []}
        assert differences["configIsComplete"] == {"old": False, "new": True}
        assert "configFormat" not in differences