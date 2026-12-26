"""extra import"""
import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.tools.fileTools.fileTool import *

class Test_fileTool_f(unittest.TestCase):
    """
        functional testing class of the FileTool

            test scenarios:
                1. End-to-end file workflow (write -> append -> metadata -> copy -> rename -> move -> delete)
                2. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                3. Data integrity & checksum verification across transfers
                4. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.baseData = {
            "id": 3101,
            "toolId": 102,
            "toolType": "fileTool",
            "toolName": "FileTool",
            "toolVersion": "1.0.0",
            "toolConfig": {"defaultEncoding": "utf-8"},
            "readOnly": False,
            "classType": "FileTool",
            "description": "File utility tool",
            "extraData": {"subsystem": "filesystem"},
            "classId": 301,
            "classLevel": 2,
            "classCode": 0x701,
            "className": "FileTool",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "FileTool class",
            "tags": ["tool", "file", "io"],
            "sourceName": "senna_kernel",
            "timeToLive": 300,
            "priority": 2
        }

    def tearDown(self):
        self.tempDir.cleanup()

    def test_scenario_end_to_end_file_lifecycle(self):
        base = Path(self.tempDir.name)
        draftPath = str(base / "report_draft.log")
        backupPath = str(base / "report_backup.log")
        archivePath = str(base / "report_archive.log")

        assert FileTool.write_file(draftPath, "INIT\n") == True
        assert FileTool.append_file(draftPath, "STEP_1\n") == True

        meta = FileTool.get_file_metadata(draftPath, includeChecksum=True)
        assert meta["fileName"] == "report_draft.log"
        assert meta["size"] == len("INIT\nSTEP_1\n")
        initialChecksum = meta["checksum"]

        assert FileTool.copy_file(draftPath, backupPath) == True
        assert FileTool.get_file_checksum(backupPath) == initialChecksum

        assert FileTool.rename_file(draftPath, "report_final.log") == True
        finalPath = str(base / "report_final.log")
        assert FileTool.file_exists(finalPath) == True

        assert FileTool.move_file(finalPath, archivePath) == True
        assert FileTool.read_file(archivePath) == "INIT\nSTEP_1\n"

        assert FileTool.delete_file(backupPath) == True
        assert FileTool.delete_file(archivePath) == True
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceTool = FileTool(**self.baseData)

        exportedDict = sourceTool.to_dict()
        exportedJson = sourceTool.to_json()
        exportedBytes = sourceTool.to_bytes()

        fromDictTool = FileTool.__init_from_dict__(exportedDict)
        fromJsonTool = FileTool.__init_from_json__(exportedJson)
        fromBytesTool = FileTool.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictTool, fromJsonTool, fromBytesTool):
            assert isinstance(reconstructed, FileTool)
            assert isinstance(reconstructed, Tool)
            assert isinstance(reconstructed, MainClass)
            assert reconstructed.uuid == sourceTool.uuid
            assert reconstructed.isConform == True
            assert reconstructed.toolName == "FileTool"

        targetTool = FileTool(readOnly=False)
        assert targetTool.from_bytes(exportedBytes) == True
        assert targetTool == sourceTool

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        tool = FileTool(**self.baseData)
        transmittedDict = tool.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedTool = FileTool(readOnly=False)
        assert receivedTool.from_dict(transmittedDict) == True
        assert receivedTool.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["toolVersion"] = "9.9.9"
        tamperedTool = FileTool(readOnly=False)
        assert tamperedTool.from_dict(tamperedDict) == True
        assert tamperedTool.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FileTool(**self.baseData)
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

