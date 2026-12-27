"""extra import"""
import tempfile
import unittest
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.tools.fileTools.bytesFileTool import *
from tests.commons.commonToolTests_f import *

class Test_bytesFileTool_f(CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileTool

            heritage:
                CommonToolTests_f

            test scenarios:
                1. End-to-end bytes workflow (write -> copy -> append -> damage -> restore -> delete)
                2. Tool saved in a bytes file and loaded from it
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    coreClass = BytesFileTool

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.baseData = {
            "id": 3101,
            "toolId": 103,
            "toolType": "bytesFileTool",
            "toolName": "BytesFileTool",
            "toolVersion": "1.0.0",
            "toolConfig": {"chunkSize": 8192},
            "readOnly": False,
            "classType": "BytesFileTool",
            "description": "Bytes file utility tool",
            "extraData": {"subsystem": "filesystem"},
            "classId": 301,
            "classLevel": 2,
            "classCode": 0x701,
            "className": "BytesFileTool",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "BytesFileTool class",
            "tags": ["tool", "file", "bytes"],
            "sourceName": "senna_kernel",
            "timeToLive": 300,
            "priority": 2
        }

    def tearDown(self):
        self.tempDir.cleanup()

    def test_scenario_end_to_end_bytes_lifecycle(self):
        base = Path(self.tempDir.name)
        imagePath = str(base / "image.bin")
        backupPath = str(base / "image_backup.bin")
        header = b"\x89PNG\r\n\x1a\n"

        assert BytesFileTool.write_bytes_file(imagePath, header) == True
        assert BytesFileTool.append_bytes_file(imagePath, b"\x00\x01\x02") == True
        assert BytesFileTool.copy_file(imagePath, backupPath) == True
        assert BytesFileTool.get_file_checksum(imagePath) == BytesFileTool.get_file_checksum(backupPath)

        assert BytesFileTool.write_bytes_file(imagePath, b"damaged") == True
        assert BytesFileTool.get_file_checksum(imagePath) != BytesFileTool.get_file_checksum(backupPath)

        assert BytesFileTool.move_file(backupPath, imagePath, overwrite=True) == True
        assert BytesFileTool.read_bytes_file(imagePath) == header + b"\x00\x01\x02"
        assert BytesFileTool.delete_file(imagePath) == True
        assert BytesFileTool.read_bytes_file(imagePath) is False

    def test_scenario_tool_saved_in_bytes_file(self):
        toolPath = str(Path(self.tempDir.name) / "tool.bin")
        sourceTool = BytesFileTool(**self.baseData)

        assert BytesFileTool.write_bytes_file(toolPath, sourceTool.to_bytes()) == True
        loadedTool = BytesFileTool.__init_from_bytes__(BytesFileTool.read_bytes_file(toolPath))
        assert loadedTool == sourceTool

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceTool = BytesFileTool(**self.baseData)

        exportedDict = sourceTool.to_dict()
        exportedJson = sourceTool.to_json()
        exportedBytes = sourceTool.to_bytes()

        fromDictTool = BytesFileTool.__init_from_dict__(exportedDict)
        fromJsonTool = BytesFileTool.__init_from_json__(exportedJson)
        fromBytesTool = BytesFileTool.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictTool, fromJsonTool, fromBytesTool):
            assert isinstance(reconstructed, BytesFileTool)
            assert isinstance(reconstructed, FileTool)
            assert isinstance(reconstructed, Tool)
            assert isinstance(reconstructed, MainClass)
            assert reconstructed.uuid == sourceTool.uuid
            assert reconstructed.isConform == True
            assert reconstructed.toolName == "BytesFileTool"

        targetTool = BytesFileTool(readOnly=False)
        assert targetTool.from_bytes(exportedBytes) == True
        assert targetTool == sourceTool
