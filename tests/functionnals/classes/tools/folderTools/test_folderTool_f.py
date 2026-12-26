"""extra import"""
import json
import os
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.tools.folderTools.folderTool import *

class Test_folderTool_f(unittest.TestCase):
    """
        functional testing class of the FolderTool

            test scenarios:
                1. End-to-end folder workflow (create -> metadata -> copy -> rename -> move -> delete)
                2. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                3. Data integrity & checksum verification across transfers
                4. Cloning, comparison (__eq__, __ne__) & diff tracking
                5. Copy independent of the original folder
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.baseData = {
            "id": 3101,
            "toolId": 102,
            "toolType": "folderTool",
            "toolName": "FolderTool",
            "toolVersion": "1.0.0",
            "toolConfig": {"includeContent": False},
            "readOnly": False,
            "classType": "FolderTool",
            "description": "Folder utility tool",
            "extraData": {"subsystem": "filesystem"},
            "classId": 301,
            "classLevel": 2,
            "classCode": 0x701,
            "className": "FolderTool",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "FolderTool class",
            "tags": ["tool", "folder", "io"],
            "sourceName": "senna_kernel",
            "timeToLive": 300,
            "priority": 2
        }

    def tearDown(self):
        self.tempDir.cleanup()

    def test_scenario_end_to_end_folder_lifecycle(self):
        base = Path(FolderTool.get_folder_path(self.tempDir.name))
        draftPath = str(base / "rapports été" / "brouillon")
        backupPath = str(base / "sauvegarde")
        archivePath = str(base / "archive")

        assert FolderTool.create_folder(draftPath, createParents=True) == True
        assert FolderTool.is_folder_empty(draftPath) == True

        (Path(draftPath) / "INIT.log").write_bytes(b"INIT")
        assert FolderTool.create_folder(str(Path(draftPath) / "étape 1")) == True
        (Path(draftPath) / "étape 1" / "STEP.log").write_bytes(b"STEP_1")

        metadata = FolderTool.get_folder_metadata(draftPath, includeContent=True)
        assert metadata["folderName"] == "brouillon"
        assert metadata["size"] == 10
        assert metadata["fileCount"] == 2
        assert metadata["subfolderCount"] == 1

        assert FolderTool.copy_folder(draftPath, backupPath) == True
        assert FolderTool.analyze_folder(backupPath) == FolderTool.analyze_folder(draftPath)

        assert FolderTool.rename_folder(draftPath, "final") == True
        assert FolderTool.move_folder(str(base / "rapports été" / "final"), archivePath) == True
        assert (Path(archivePath) / "étape 1" / "STEP.log").read_bytes() == b"STEP_1"

        assert FolderTool.delete_folder(str(base / "rapports été")) == True
        assert FolderTool.delete_folder(archivePath) == False
        assert FolderTool.delete_folder(archivePath, deleteContent=True) == True
        assert os.listdir(base) == ["sauvegarde"]

    def test_scenario_copy_is_independent(self):
        base = Path(FolderTool.get_folder_path(self.tempDir.name))
        originalPath = str(base / "original")
        copyPath = str(base / "copy")
        assert FolderTool.create_folder(originalPath) == True
        (Path(originalPath) / "data.txt").write_bytes(b"original")
        assert FolderTool.copy_folder(originalPath, copyPath) == True

        (Path(copyPath) / "data.txt").write_bytes(b"modified")
        assert (Path(originalPath) / "data.txt").read_bytes() == b"original"

        assert FolderTool.delete_folder(copyPath, deleteContent=True) == True
        assert (Path(originalPath) / "data.txt").read_bytes() == b"original"

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceTool = FolderTool(**self.baseData)

        exportedDict = sourceTool.to_dict()
        exportedJson = sourceTool.to_json()
        exportedBytes = sourceTool.to_bytes()

        fromDictTool = FolderTool.__init_from_dict__(exportedDict)
        fromJsonTool = FolderTool.__init_from_json__(exportedJson)
        fromBytesTool = FolderTool.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictTool, fromJsonTool, fromBytesTool):
            assert isinstance(reconstructed, FolderTool)
            assert isinstance(reconstructed, Tool)
            assert isinstance(reconstructed, MainClass)
            assert reconstructed.uuid == sourceTool.uuid
            assert reconstructed.isConform == True
            assert reconstructed.toolName == "FolderTool"

        targetTool = FolderTool(readOnly=False)
        assert targetTool.from_bytes(exportedBytes) == True
        assert targetTool == sourceTool

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        tool = FolderTool(**self.baseData)
        transmittedDict = tool.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedTool = FolderTool(readOnly=False)
        assert receivedTool.from_dict(transmittedDict) == True
        assert receivedTool.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["toolVersion"] = "9.9.9"
        tamperedTool = FolderTool(readOnly=False)
        assert tamperedTool.from_dict(tamperedDict) == True
        assert tamperedTool.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FolderTool(**self.baseData)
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