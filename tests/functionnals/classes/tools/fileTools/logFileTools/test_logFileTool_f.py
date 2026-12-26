"""extra import"""
import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.tools.fileTools.logFileTools.logFileTool import *

class Test_logFileTool_f(unittest.TestCase):
    """
        functional testing class of the LogFileTool

            test scenarios:
                1. End-to-end log workflow (append -> filter -> summary -> rotate -> read the archives)
                2. Log written by several tools and damaged by a stop of the computer
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.baseData = {
            "id": 3101,
            "toolId": 103,
            "toolType": "logFileTool",
            "toolName": "LogFileTool",
            "toolVersion": "1.0.0",
            "toolConfig": {"chunkSize": 8192},
            "readOnly": False,
            "classType": "LogFileTool",
            "description": "Log file tool",
            "extraData": {"subsystem": "filesystem"},
            "classId": 301,
            "classLevel": 2,
            "classCode": 0x701,
            "className": "LogFileTool",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "LogFileTool class",
            "tags": ["tool", "file", "log"],
            "sourceName": "senna_kernel",
            "timeToLive": 300,
            "priority": 2
        }

    def tearDown(self):
        self.tempDir.cleanup()

    def test_scenario_end_to_end_log_lifecycle(self):
        logPath = str(Path(self.tempDir.name) / "application.log")

        for hour, level, message in [(8, "INFO", "start"), (9, "DEBUG", "step 1"), (10, "ERROR", "failure\nof the step 2"), (11, "INFO", "stop")]:
            assert LogFileTool.append_log_entry(logPath, message, level=level, sourceName="application", entryDatetime=datetime(2026, 1, 1, hour, tzinfo=timezone.utc)) == True

        assert [entry["message"] for entry in LogFileTool.read_log_entries(logPath, minimumLevel="WARNING")] == ["failure\nof the step 2"]
        assert [entry["message"] for entry in LogFileTool.read_log_entries(logPath, startDatetime=datetime(2026, 1, 1, 9, tzinfo=timezone.utc), endDatetime=datetime(2026, 1, 1, 10, tzinfo=timezone.utc))] == ["step 1", "failure\nof the step 2"]
        assert LogFileTool.read_log_summary(logPath)["levelCounts"]["INFO"] == 2

        # The log is too big: it becomes an archive and a new log begins
        assert LogFileTool.is_log_rotation_needed(logPath, 50) == True
        assert LogFileTool.rotate_log_file(logPath, maxArchives=2) == True
        assert LogFileTool.append_log_entry(logPath, "new log") == True
        assert LogFileTool.is_log_rotation_needed(logPath, 100_000) == False

        archives = LogFileTool.get_log_archives(logPath)
        assert len(archives) == 1
        assert len(LogFileTool.read_log_entries(archives[0])) == 4
        assert [entry["message"] for entry in LogFileTool.read_log_entries(logPath)] == ["new log"]

    def test_scenario_shared_and_damaged_log(self):
        logPath = str(Path(self.tempDir.name) / "shared.log")
        tools = [LogFileTool(id=number) for number in range(1, 4)]

        for tool in tools:
            assert tool.append_log_entry(logPath, "ready", sourceName=f"tool {tool.id}") == True

        # The computer stops during the writing of an entry
        with open(logPath, "ab") as fileHandle:
            fileHandle.write(b"2026-01-01T00:0")

        assert tools[0].append_log_entry(logPath, "restarted", sourceName="tool 1") == True
        assert [entry["sourceName"] for entry in LogFileTool.read_log_entries(logPath)] == ["tool 1", "tool 2", "tool 3", "tool 1"]
        assert LogFileTool.read_log_entries(logPath, maxEntries=1)[0]["message"] == "restarted"
        assert LogFileTool.read_log_summary(logPath)["damagedLineCount"] == 1

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceTool = LogFileTool(**self.baseData)

        exportedDict = sourceTool.to_dict()
        exportedJson = sourceTool.to_json()
        exportedBytes = sourceTool.to_bytes()

        fromDictTool = LogFileTool.__init_from_dict__(exportedDict)
        fromJsonTool = LogFileTool.__init_from_json__(exportedJson)
        fromBytesTool = LogFileTool.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictTool, fromJsonTool, fromBytesTool):
            assert isinstance(reconstructed, LogFileTool)
            assert isinstance(reconstructed, FileTool)
            assert isinstance(reconstructed, Tool)
            assert isinstance(reconstructed, MainClass)
            assert reconstructed.uuid == sourceTool.uuid
            assert reconstructed.isConform == True
            assert reconstructed.toolName == "LogFileTool"

        targetTool = LogFileTool(readOnly=False)
        assert targetTool.from_bytes(exportedBytes) == True
        assert targetTool == sourceTool

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        tool = LogFileTool(**self.baseData)
        transmittedDict = tool.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedTool = LogFileTool(readOnly=False)
        assert receivedTool.from_dict(transmittedDict) == True
        assert receivedTool.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["toolVersion"] = "9.9.9"
        tamperedTool = LogFileTool(readOnly=False)
        assert tamperedTool.from_dict(tamperedDict) == True
        assert tamperedTool.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = LogFileTool(**self.baseData)
            cloneTool = original.clone(readOnly=False)

            assert isinstance(cloneTool, LogFileTool)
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
