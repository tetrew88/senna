"""extra import"""
import tempfile
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.utils.files.configFiles.jsonConfigFile import *

class Test_jsonConfigFile_f(unittest.TestCase):
    """
        functional testing class of the JsonConfigFile

            test scenarios:
                1. Follow of a json config file on the disk (creation, update, corruption, repair, deletion)
                2. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                3. Cloning, comparison (__eq__, __ne__) & diff tracking
                4. File without the .json extension
                5. Config completed key after key
                6. Use as JsonFile and as ConfigFile
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.directory = FileTool.get_file_path(self.tempDir.name)
        self.settingsPath = str(Path(self.directory) / "réglages été.json")

    def tearDown(self):
        self.tempDir.cleanup()

    def test_scenario_follow_json_file(self):
        jsonConfigFile = JsonConfigFile(self.settingsPath, readOnly=False)
        assert jsonConfigFile.fileExists == False
        assert jsonConfigFile.jsonIsValid == False

        assert JsonFileTool.write_json_file(jsonConfigFile.filePath, {"thème": "sombre"}) == True
        assert jsonConfigFile.refresh() == True
        assert jsonConfigFile.fileExists == True
        assert jsonConfigFile.jsonIsValid == True
        assert jsonConfigFile.jsonKeys == ["thème"]

        assert JsonFileTool.update_json_file(jsonConfigFile.filePath, {"langue": "fr"}) == True
        assert jsonConfigFile.refresh() == True
        assert jsonConfigFile.jsonKeys == ["thème", "langue"]
        assert jsonConfigFile.jsonLength == 2

        assert FileTool.append_file(jsonConfigFile.filePath, "}") == True
        assert jsonConfigFile.refresh() == True
        assert jsonConfigFile.fileExists == True
        assert jsonConfigFile.jsonIsValid == False
        assert jsonConfigFile.jsonRootType == ""

        assert JsonFileTool.write_json_file(jsonConfigFile.filePath, ["fr", "en"]) == True
        assert jsonConfigFile.refresh() == True
        assert jsonConfigFile.jsonRootType == "array"
        assert jsonConfigFile.jsonLength == 2

        assert FileTool.delete_file(jsonConfigFile.filePath) == True
        assert jsonConfigFile.refresh() == True
        assert jsonConfigFile.fileExists == False
        assert jsonConfigFile.jsonIsValid == False
        assert jsonConfigFile.isConform == True

    def test_scenario_serialization_pipeline(self):
        JsonFileTool.write_json_file(self.settingsPath, {"thème": "sombre", "langue": "fr"})
        sourceFile = JsonConfigFile(self.settingsPath, readOnly=False, tags=["settings"])

        exportedBytes = sourceFile.to_bytes()

        for reconstructed in (JsonConfigFile.__init_from_dict__(sourceFile.to_dict()), JsonConfigFile.__init_from_json__(sourceFile.to_json()), JsonConfigFile.__init_from_bytes__(exportedBytes)):
            assert isinstance(reconstructed, JsonConfigFile)
            assert reconstructed == sourceFile
            assert reconstructed.checksum == sourceFile.checksum
            assert reconstructed.jsonKeys == ["thème", "langue"]

        targetFile = JsonConfigFile(readOnly=False)
        assert targetFile.from_bytes(exportedBytes) == True
        assert targetFile == sourceFile

    def test_scenario_clone_and_diff_tracking(self):
        JsonFileTool.write_json_file(self.settingsPath, {"langue": "fr"})

        with freeze_time("2026-01-01 09:00:00"):
            original = JsonConfigFile(self.settingsPath, readOnly=False)
            cloneFile = original.clone()
            assert isinstance(cloneFile, JsonConfigFile)
            assert cloneFile != original

            cloneFile._uuid = original.uuid
            assert cloneFile == original
            assert original.diff(cloneFile) == {}

        JsonFileTool.update_json_file(self.settingsPath, {"thème": "sombre"})
        assert cloneFile.refresh() == True
        differences = original.diff(cloneFile)
        assert differences["jsonKeys"] == {"old": ["langue"], "new": ["langue", "thème"]}
        assert differences["jsonLength"] == {"old": 1, "new": 2}
        assert "jsonRootType" not in differences

    def test_scenario_other_extension(self):
        configPath = str(Path(self.directory) / "senna.config")
        JsonFileTool.write_json_file(configPath, {"langue": "fr"})

        jsonConfigFile = JsonConfigFile(configPath)
        assert jsonConfigFile.fileExtension == ".config"
        assert jsonConfigFile.jsonIsValid == True
        assert jsonConfigFile.configFormat == "json"
        assert jsonConfigFile.configIsValid == True

    def test_scenario_config_completed_key_after_key(self):
        jsonConfigFile = JsonConfigFile(self.settingsPath, configRequiredKeys=["langue", "thème"], readOnly=False)
        assert jsonConfigFile.configMissingKeys == ["langue", "thème"]

        assert JsonFileTool.write_json_file(jsonConfigFile.filePath, {"langue": "fr"}) == True
        assert jsonConfigFile.refresh() == True
        assert jsonConfigFile.configIsValid == True
        assert jsonConfigFile.configMissingKeys == ["thème"]
        assert jsonConfigFile.configIsComplete == False

        assert JsonFileTool.update_json_file(jsonConfigFile.filePath, {"thème": "sombre"}) == True
        assert jsonConfigFile.refresh() == True
        assert jsonConfigFile.configIsComplete == True

        assert JsonFileTool.write_json_file(jsonConfigFile.filePath, ["langue", "thème"]) == True
        assert jsonConfigFile.refresh() == True
        assert jsonConfigFile.jsonIsValid == True
        assert jsonConfigFile.configIsValid == False
        assert jsonConfigFile.configIsComplete == False

    def test_scenario_same_informations_as_its_mothers(self):
        JsonFileTool.write_json_file(self.settingsPath, {"langue": "fr", "thème": "sombre"})
        jsonConfigFile = JsonConfigFile(self.settingsPath)
        jsonFile = JsonFile(self.settingsPath)
        configFile = ConfigFile(self.settingsPath)

        for attrName in ["filePath", "fileChecksum", "jsonIsValid", "jsonRootType", "jsonKeys", "jsonLength"]:
            assert getattr(jsonConfigFile, attrName) == getattr(jsonFile, attrName)
        for attrName in ["filePath", "fileChecksum", "configFormat", "configIsValid", "configKeys", "configIsComplete"]:
            assert getattr(jsonConfigFile, attrName) == getattr(configFile, attrName)