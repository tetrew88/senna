"""extra import"""
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.tools.fileTools.logFileTools.bytesLogFileTool import *
from tests.commons.commonToolTests_f import *

class Test_bytesLogFileTool_f(CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileTool

            heritage:
                CommonToolTests_f

            test scenarios:
                1. End-to-end log workflow (append -> filter -> summary -> rotate -> read the archives)
                2. Log written by several tools and damaged by a stop of the computer
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    coreClass = BytesLogFileTool

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.baseData = {
            "id": 3101,
            "toolId": 103,
            "toolType": "bytesLogFileTool",
            "toolName": "BytesLogFileTool",
            "toolVersion": "1.0.0",
            "toolConfig": {"chunkSize": 8192},
            "readOnly": False,
            "classType": "BytesLogFileTool",
            "description": "Bytes log file tool",
            "extraData": {"subsystem": "filesystem"},
            "classId": 301,
            "classLevel": 2,
            "classCode": 0x701,
            "className": "BytesLogFileTool",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "BytesLogFileTool class",
            "tags": ["tool", "file", "log"],
            "sourceName": "senna_kernel",
            "timeToLive": 300,
            "priority": 2
        }

    def tearDown(self):
        self.tempDir.cleanup()

    def test_scenario_end_to_end_log_lifecycle(self):
        logPath = str(Path(self.tempDir.name) / "application.log")

        for hour, level, message in [(8, "INFO", b"start"), (9, "DEBUG", b"step 1"), (10, "ERROR", b"failure\nof the step 2"), (11, "INFO", b"stop")]:
            assert BytesLogFileTool.append_log_entry(logPath, message, level=level, sourceName="application", entryDatetime=datetime(2026, 1, 1, hour, tzinfo=timezone.utc)) == True

        assert [entry["message"] for entry in BytesLogFileTool.read_log_entries(logPath, minimumLevel="WARNING")] == [b"failure\nof the step 2"]
        assert [entry["message"] for entry in BytesLogFileTool.read_log_entries(logPath, startDatetime=datetime(2026, 1, 1, 9, tzinfo=timezone.utc), endDatetime=datetime(2026, 1, 1, 10, tzinfo=timezone.utc))] == [b"step 1", b"failure\nof the step 2"]
        assert BytesLogFileTool.read_log_summary(logPath)["levelCounts"]["INFO"] == 2

        # The log is too big: it becomes an archive and a new log begins
        assert BytesLogFileTool.is_log_rotation_needed(logPath, 50) == True
        assert BytesLogFileTool.rotate_log_file(logPath, maxArchives=2) == True
        assert BytesLogFileTool.append_log_entry(logPath, b"new log") == True
        assert BytesLogFileTool.is_log_rotation_needed(logPath, 100_000) == False

        archives = BytesLogFileTool.get_log_archives(logPath)
        assert len(archives) == 1
        assert len(BytesLogFileTool.read_log_entries(archives[0])) == 4
        assert [entry["message"] for entry in BytesLogFileTool.read_log_entries(logPath)] == [b"new log"]

    def test_scenario_shared_and_damaged_log(self):
        logPath = str(Path(self.tempDir.name) / "shared.log")
        tools = [BytesLogFileTool(id=number) for number in range(1, 4)]

        for tool in tools:
            assert tool.append_log_entry(logPath, b"ready", sourceName=f"tool {tool.id}") == True

        # The computer stops during the writing of an entry
        with open(logPath, "ab") as fileHandle:
            fileHandle.write(b"2026-01-01T00:0")

        assert tools[0].append_log_entry(logPath, b"restarted", sourceName="tool 1") == True
        assert [entry["sourceName"] for entry in BytesLogFileTool.read_log_entries(logPath)] == ["tool 1", "tool 2", "tool 3", "tool 1"]
        assert BytesLogFileTool.read_log_entries(logPath, maxEntries=1)[0]["message"] == b"restarted"
        assert BytesLogFileTool.read_log_summary(logPath)["damagedLineCount"] == 1

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceTool = BytesLogFileTool(**self.baseData)

        exportedDict = sourceTool.to_dict()
        exportedJson = sourceTool.to_json()
        exportedBytes = sourceTool.to_bytes()

        fromDictTool = BytesLogFileTool.__init_from_dict__(exportedDict)
        fromJsonTool = BytesLogFileTool.__init_from_json__(exportedJson)
        fromBytesTool = BytesLogFileTool.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictTool, fromJsonTool, fromBytesTool):
            assert isinstance(reconstructed, BytesLogFileTool)
            assert isinstance(reconstructed, BytesFileTool)
            assert isinstance(reconstructed, LogFileTool)
            assert isinstance(reconstructed, FileTool)
            assert isinstance(reconstructed, Tool)
            assert isinstance(reconstructed, MainClass)
            assert reconstructed.uuid == sourceTool.uuid
            assert reconstructed.isConform == True
            assert reconstructed.toolName == "BytesLogFileTool"

        targetTool = BytesLogFileTool(readOnly=False)
        assert targetTool.from_bytes(exportedBytes) == True
        assert targetTool == sourceTool
