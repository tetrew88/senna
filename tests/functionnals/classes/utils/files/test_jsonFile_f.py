"""extra import"""
import tempfile
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.utils.files.jsonFile import *

class Test_jsonFile_f(unittest.TestCase):
    """
        functional testing class of the JsonFile

            test scenarios:
                1. Follow of a json file on the disk (creation, update, corruption, repair, deletion)
                2. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                3. Cloning, comparison (__eq__, __ne__) & diff tracking
                4. File without the .json extension
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.directory = FileTool.get_file_path(self.tempDir.name)
        self.settingsPath = str(Path(self.directory) / "réglages été.json")

    def tearDown(self):
        self.tempDir.cleanup()

    def test_scenario_follow_json_file(self):
        jsonFile = JsonFile(self.settingsPath, readOnly=False)
        assert jsonFile.fileExists == False
        assert jsonFile.jsonIsValid == False

        assert JsonFileTool.write_json_file(jsonFile.filePath, {"thème": "sombre"}) == True
        assert jsonFile.refresh() == True
        assert jsonFile.fileExists == True
        assert jsonFile.jsonIsValid == True
        assert jsonFile.jsonKeys == ["thème"]

        assert JsonFileTool.update_json_file(jsonFile.filePath, {"langue": "fr"}) == True
        assert jsonFile.refresh() == True
        assert jsonFile.jsonKeys == ["thème", "langue"]
        assert jsonFile.jsonLength == 2

        assert FileTool.append_file(jsonFile.filePath, "}") == True
        assert jsonFile.refresh() == True
        assert jsonFile.fileExists == True
        assert jsonFile.jsonIsValid == False
        assert jsonFile.jsonRootType == ""

        assert JsonFileTool.write_json_file(jsonFile.filePath, ["fr", "en"]) == True
        assert jsonFile.refresh() == True
        assert jsonFile.jsonRootType == "array"
        assert jsonFile.jsonLength == 2

        assert FileTool.delete_file(jsonFile.filePath) == True
        assert jsonFile.refresh() == True
        assert jsonFile.fileExists == False
        assert jsonFile.jsonIsValid == False
        assert jsonFile.isConform == True

    def test_scenario_serialization_pipeline(self):
        JsonFileTool.write_json_file(self.settingsPath, {"thème": "sombre", "langue": "fr"})
        sourceFile = JsonFile(self.settingsPath, readOnly=False, tags=["settings"])

        exportedBytes = sourceFile.to_bytes()

        for reconstructed in (JsonFile.__init_from_dict__(sourceFile.to_dict()), JsonFile.__init_from_json__(sourceFile.to_json()), JsonFile.__init_from_bytes__(exportedBytes)):
            assert isinstance(reconstructed, JsonFile)
            assert reconstructed == sourceFile
            assert reconstructed.checksum == sourceFile.checksum
            assert reconstructed.jsonKeys == ["thème", "langue"]

        targetFile = JsonFile(readOnly=False)
        assert targetFile.from_bytes(exportedBytes) == True
        assert targetFile == sourceFile

    def test_scenario_clone_and_diff_tracking(self):
        JsonFileTool.write_json_file(self.settingsPath, {"langue": "fr"})

        with freeze_time("2026-01-01 09:00:00"):
            original = JsonFile(self.settingsPath, readOnly=False)
            cloneFile = original.clone()
            assert isinstance(cloneFile, JsonFile)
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

        jsonFile = JsonFile(configPath)
        assert jsonFile.fileExtension == ".config"
        assert jsonFile.jsonIsValid == True