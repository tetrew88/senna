"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.tools.tool import *

class Test_tool_f(unittest.TestCase):
    """
        functional testing class of the Tool

            test scenarios:
                1. Tool configuration & lifecycle (configure, update, lock/unlock)
                2. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                3. Data integrity & checksum verification across transfers
                4. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 3001,
            "toolId": 101,
            "toolType": "fileTool",
            "toolName": "FilePathTool",
            "toolVersion": "1.0.0",
            "toolConfig": {"rootPath": "/var/senna", "followSymlinks": False},
            "readOnly": False,
            "classType": "Tool",
            "description": "File path utility tool",
            "extraData": {"subsystem": "filesystem"},
            "classId": 300,
            "classLevel": 2,
            "classCode": 0x700,
            "className": "Tool",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Tool base class",
            "tags": ["tool", "core", "file"],
            "sourceName": "senna_kernel",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_tool_configuration_and_lifecycle(self):
        with freeze_time("2026-01-01 10:00:00"):
            tool = Tool(**self.baseData)
            assert tool.isConform == True
            assert tool.toolName == "FilePathTool"

        with freeze_time("2026-01-01 10:05:00"):
            assert tool.configure({"maxDepth": 5}) == True
            assert tool.toolConfig["maxDepth"] == 5
            assert tool.update({"toolVersion": "1.1.0"}) == True
            assert tool.toolVersion == "1.1.0"

        assert tool.lock() == True
        assert tool.configure({"maxDepth": 10}) == False
        assert tool.update({"toolVersion": "2.0.0"}) == False
        assert tool.unlock() == True
        assert tool.configure({"maxDepth": 10}) == True
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceTool = Tool(**self.baseData)

        exportedDict = sourceTool.to_dict()
        exportedJson = sourceTool.to_json()
        exportedBytes = sourceTool.to_bytes()

        fromDictTool = Tool.__init_from_dict__(exportedDict)
        fromJsonTool = Tool.__init_from_json__(exportedJson)
        fromBytesTool = Tool.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictTool, fromJsonTool, fromBytesTool):
            assert isinstance(reconstructed, Tool)
            assert isinstance(reconstructed, MainClass)
            assert reconstructed.uuid == sourceTool.uuid
            assert reconstructed.isConform == True
            assert reconstructed.toolName == "FilePathTool"
            assert reconstructed.toolConfig == {"rootPath": "/var/senna", "followSymlinks": False}

        targetTool = Tool(readOnly=False)
        assert targetTool.from_bytes(exportedBytes) == True
        assert targetTool == sourceTool

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        tool = Tool(**self.baseData)
        transmittedDict = tool.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedTool = Tool(readOnly=False)
        assert receivedTool.from_dict(transmittedDict) == True
        assert receivedTool.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["toolVersion"] = "9.9.9"
        tamperedTool = Tool(readOnly=False)
        assert tamperedTool.from_dict(tamperedDict) == True
        assert tamperedTool.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = Tool(**self.baseData)
            cloneTool = original.clone(readOnly=False)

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