"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.utils.files.configFiles.bytesConfigFile import *

class Test_bytesConfigFile_f(unittest.TestCase):
    """
        functional testing class of the BytesConfigFile

            test scenarios:
                1. Follow of a bytes config file on the disk (creation, corruption, replacement, repair, deletion)
                2. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                3. Cloning, comparison (__eq__, __ne__) & diff tracking
                4. File whatever its extension
                5. Config completed key after key
                6. Config written with the to_bytes method of a class
                7. Use as BytesFile and as ConfigFile
                8. Very big file who is not a config: only the beginning is read
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.directory = FileTool.get_file_path(self.tempDir.name)
        self.settingsPath = str(Path(self.directory) / "réglages été.bin")

    def tearDown(self):
        self.tempDir.cleanup()

    def write_config(self, filePath: str, data: dict):
        return BytesFileTool.write_bytes_file(filePath, json.dumps(data).encode(BYTES_ENCODING))

    def test_scenario_follow_bytes_config_file(self):
        bytesConfigFile = BytesConfigFile(self.settingsPath, readOnly=False)
        assert bytesConfigFile.fileExists == False
        assert bytesConfigFile.configIsValid == False

        assert self.write_config(bytesConfigFile.filePath, {"thème": "sombre"}) == True
        assert bytesConfigFile.refresh() == True
        assert bytesConfigFile.fileExists == True
        assert bytesConfigFile.bytesIsAnalyzed == True
        assert bytesConfigFile.configIsValid == True
        assert bytesConfigFile.configKeys == ["thème"]

        assert BytesFileTool.append_bytes_file(bytesConfigFile.filePath, b"\xff") == True
        assert bytesConfigFile.refresh() == True
        assert bytesConfigFile.bytesIsAnalyzed == True
        assert bytesConfigFile.configIsValid == False
        assert bytesConfigFile.configKeys == []

        # the config was replaced by an image: the format explains why the config is not valid
        assert BytesFileTool.write_bytes_file(bytesConfigFile.filePath, b"\x89PNG\r\n\x1a\n\x00") == True
        assert bytesConfigFile.refresh() == True
        assert bytesConfigFile.bytesFormat == "png"
        assert bytesConfigFile.configIsValid == False

        assert self.write_config(bytesConfigFile.filePath, {"langue": "fr"}) == True
        assert bytesConfigFile.refresh() == True
        assert bytesConfigFile.bytesFormat == ""
        assert bytesConfigFile.configKeys == ["langue"]

        assert FileTool.delete_file(bytesConfigFile.filePath) == True
        assert bytesConfigFile.refresh() == True
        assert bytesConfigFile.fileExists == False
        assert bytesConfigFile.configIsValid == False
        assert bytesConfigFile.isConform == True

    def test_scenario_serialization_pipeline(self):
        self.write_config(self.settingsPath, {"thème": "sombre", "langue": "fr"})
        sourceFile = BytesConfigFile(self.settingsPath, readOnly=False, tags=["settings"])

        exportedBytes = sourceFile.to_bytes()

        for reconstructed in (BytesConfigFile.__init_from_dict__(sourceFile.to_dict()), BytesConfigFile.__init_from_json__(sourceFile.to_json()), BytesConfigFile.__init_from_bytes__(exportedBytes)):
            assert isinstance(reconstructed, BytesConfigFile)
            assert reconstructed == sourceFile
            assert reconstructed.checksum == sourceFile.checksum
            assert reconstructed.configKeys == ["thème", "langue"]

        targetFile = BytesConfigFile(readOnly=False)
        assert targetFile.from_bytes(exportedBytes) == True
        assert targetFile == sourceFile

    def test_scenario_clone_and_diff_tracking(self):
        self.write_config(self.settingsPath, {"langue": "fr"})

        with freeze_time("2026-01-01 09:00:00"):
            original = BytesConfigFile(self.settingsPath, readOnly=False)
            cloneFile = original.clone()
            assert isinstance(cloneFile, BytesConfigFile)
            assert cloneFile != original

            cloneFile._uuid = original.uuid
            assert cloneFile == original
            assert original.diff(cloneFile) == {}

        self.write_config(self.settingsPath, {"langue": "fr", "thème": "sombre"})
        assert cloneFile.refresh() == True
        differences = original.diff(cloneFile)
        assert differences["configKeys"] == {"old": ["langue"], "new": ["langue", "thème"]}
        assert "configIsValid" not in differences
        assert "bytesFormat" not in differences

    def test_scenario_other_extension(self):
        for fileName in ("senna.dat", "senna.ini", "senna.json", "senna"):
            configPath = str(Path(self.directory) / fileName)
            self.write_config(configPath, {"langue": "fr"})

            bytesConfigFile = BytesConfigFile(configPath)
            assert bytesConfigFile.fileName == fileName
            assert bytesConfigFile.configFormat == "bytes"
            assert bytesConfigFile.configIsValid == True

    def test_scenario_config_completed_key_after_key(self):
        bytesConfigFile = BytesConfigFile(self.settingsPath, configRequiredKeys=["langue", "thème"], readOnly=False)
        assert bytesConfigFile.configMissingKeys == ["langue", "thème"]

        assert self.write_config(bytesConfigFile.filePath, {"langue": "fr"}) == True
        assert bytesConfigFile.refresh() == True
        assert bytesConfigFile.configIsValid == True
        assert bytesConfigFile.configMissingKeys == ["thème"]
        assert bytesConfigFile.configIsComplete == False

        assert self.write_config(bytesConfigFile.filePath, {"langue": "fr", "thème": "sombre"}) == True
        assert bytesConfigFile.refresh() == True
        assert bytesConfigFile.configIsComplete == True

        assert BytesFileTool.write_bytes_file(bytesConfigFile.filePath, b'["langue", "theme"]') == True
        assert bytesConfigFile.refresh() == True
        assert bytesConfigFile.bytesIsAnalyzed == True
        assert bytesConfigFile.configIsValid == False
        assert bytesConfigFile.configIsComplete == False

    def test_scenario_config_written_with_to_bytes(self):
        savedClass = MainClass(description="réglages")
        assert BytesFileTool.write_bytes_file(self.settingsPath, savedClass.to_bytes()) == True

        bytesConfigFile = BytesConfigFile(self.settingsPath, configRequiredKeys=["uuid", "description"])
        assert bytesConfigFile.configIsValid == True
        assert bytesConfigFile.configIsComplete == True
        assert bytesConfigFile.configKeys == list(savedClass.to_dict().keys())

    def test_scenario_same_informations_as_its_mothers(self):
        configPath = str(Path(self.directory) / "settings.json")
        self.write_config(configPath, {"langue": "fr", "thème": "sombre"})
        bytesConfigFile = BytesConfigFile(configPath)
        bytesFile = BytesFile(configPath)
        configFile = ConfigFile(configPath)

        for attrName in ["filePath", "fileChecksum", "bytesIsAnalyzed", "bytesFormat", "bytesIsBinary"]:
            assert getattr(bytesConfigFile, attrName) == getattr(bytesFile, attrName)
        for attrName in ["filePath", "fileChecksum", "configIsValid", "configKeys", "configIsComplete"]:
            assert getattr(bytesConfigFile, attrName) == getattr(configFile, attrName)

    def test_scenario_big_file(self):
        with Path(self.settingsPath).open("wb") as fileHandle:
            fileHandle.write(b"SQLite format 3\x00")
            fileHandle.truncate(50_000_000)

        with mock.patch.object(BytesFileTool, "read_bytes_file", side_effect=AssertionError("all the content is loaded")):
            bytesConfigFile = BytesConfigFile(self.settingsPath, includeChecksum=False)
        assert bytesConfigFile.fileSize == 50_000_000
        assert bytesConfigFile.bytesFormat == "sqlite"
        assert bytesConfigFile.configIsValid == False