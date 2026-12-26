"""extra import"""
import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.tools.fileTools.jsonFileTool import *

class Test_jsonFileTool_f(unittest.TestCase):
    """
        functional testing class of the JsonFileTool

            test scenarios:
                1. End-to-end json workflow (write -> copy -> update -> damage -> restore -> delete)
                2. Tool saved in a json file and loaded from it
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.baseData = {
            "id": 3101,
            "toolId": 102,
            "toolType": "jsonFileTool",
            "toolName": "JsonFileTool",
            "toolVersion": "1.0.0",
            "toolConfig": {"defaultEncoding": "utf-8"},
            "readOnly": False,
            "classType": "JsonFileTool",
            "description": "Json file utility tool",
            "extraData": {"subsystem": "filesystem"},
            "classId": 301,
            "classLevel": 2,
            "classCode": 0x701,
            "className": "JsonFileTool",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "JsonFileTool class",
            "tags": ["tool", "file", "json"],
            "sourceName": "senna_kernel",
            "timeToLive": 300,
            "priority": 2
        }

    def tearDown(self):
        self.tempDir.cleanup()

    def test_scenario_end_to_end_json_lifecycle(self):
        base = Path(self.tempDir.name)
        settingsPath = str(base / "settings.json")
        backupPath = str(base / "settings_backup.json")

        assert JsonFileTool.write_json_file(settingsPath, {"language": "fr", "window": {"width": 800, "height": 600}}) == True
        assert JsonFileTool.is_json_file(settingsPath) == True
        assert JsonFileTool.copy_file(settingsPath, backupPath) == True

        assert JsonFileTool.update_json_file(settingsPath, {"window": {"width": 1024}, "theme": None}) == True
        assert JsonFileTool.read_json_file(settingsPath) == {"language": "fr", "window": {"width": 1024, "height": 600}, "theme": None}

        assert JsonFileTool.append_file(settingsPath, "damaged") == True
        assert JsonFileTool.is_json_file(settingsPath) == False
        assert JsonFileTool.update_json_file(settingsPath, {"theme": "dark"}) == False

        assert JsonFileTool.move_file(backupPath, settingsPath, overwrite=True) == True
        assert JsonFileTool.read_json_file(settingsPath) == {"language": "fr", "window": {"width": 800, "height": 600}}
        assert JsonFileTool.delete_file(settingsPath) == True

    def test_scenario_tool_saved_in_json_file(self):
        toolPath = str(Path(self.tempDir.name) / "tool.json")
        sourceTool = JsonFileTool(**self.baseData)

        assert JsonFileTool.write_json_file(toolPath, sourceTool.to_dict()) == True
        loadedTool = JsonFileTool.__init_from_dict__(JsonFileTool.read_json_file(toolPath))
        assert loadedTool == sourceTool

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceTool = JsonFileTool(**self.baseData)

        exportedDict = sourceTool.to_dict()
        exportedJson = sourceTool.to_json()
        exportedBytes = sourceTool.to_bytes()

        fromDictTool = JsonFileTool.__init_from_dict__(exportedDict)
        fromJsonTool = JsonFileTool.__init_from_json__(exportedJson)
        fromBytesTool = JsonFileTool.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictTool, fromJsonTool, fromBytesTool):
            assert isinstance(reconstructed, JsonFileTool)
            assert isinstance(reconstructed, FileTool)
            assert isinstance(reconstructed, Tool)
            assert isinstance(reconstructed, MainClass)
            assert reconstructed.uuid == sourceTool.uuid
            assert reconstructed.isConform == True
            assert reconstructed.toolName == "JsonFileTool"

        targetTool = JsonFileTool(readOnly=False)
        assert targetTool.from_bytes(exportedBytes) == True
        assert targetTool == sourceTool

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        tool = JsonFileTool(**self.baseData)
        transmittedDict = tool.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedTool = JsonFileTool(readOnly=False)
        assert receivedTool.from_dict(transmittedDict) == True
        assert receivedTool.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["toolVersion"] = "9.9.9"
        tamperedTool = JsonFileTool(readOnly=False)
        assert tamperedTool.from_dict(tamperedDict) == True
        assert tamperedTool.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = JsonFileTool(**self.baseData)
            cloneTool = original.clone(readOnly=False)

            assert isinstance(cloneTool, JsonFileTool)
            assert cloneTool.uuid != original.uuid
            assert cloneTool != original

            cloneTool._uuid = original.uuid
            cloneTool._instantiationDatetime = original.instantiationDatetime
            cloneTool._lastModificationDatetime = original.lastModificationDatetime
            assert cloneTool == original
            assert original.diff(cloneTool) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneTool.toolVersion = "1.1.0"
            differences = original.diff(cloneTool)
            assert differences["toolVersion"] == {"old": "1.0.0", "new": "1.1.0"}
