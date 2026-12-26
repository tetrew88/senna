"""extra import"""
import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.tools.fileTools.logFileTools.jsonLogFileTool import *

class Test_jsonLogFileTool_f(unittest.TestCase):
    """
        functional testing class of the JsonLogFileTool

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
            "toolType": "jsonLogFileTool",
            "toolName": "JsonLogFileTool",
            "toolVersion": "1.0.0",
            "toolConfig": {"chunkSize": 8192},
            "readOnly": False,
            "classType": "JsonLogFileTool",
            "description": "Json log file tool",
            "extraData": {"subsystem": "filesystem"},
            "classId": 301,
            "classLevel": 2,
            "classCode": 0x701,
            "className": "JsonLogFileTool",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "JsonLogFileTool class",
            "tags": ["tool", "file", "log"],
            "sourceName": "senna_kernel",
            "timeToLive": 300,
            "priority": 2
        }

    def tearDown(self):
        self.tempDir.cleanup()

    def test_scenario_end_to_end_log_lifecycle(self):
        logPath = str(Path(self.tempDir.name) / "application.jsonl")

        for hour, level, message in [(8, "INFO", "start"), (9, "DEBUG", "step 1"), (10, "ERROR", "failure\nof the step 2"), (11, "INFO", "stop")]:
            assert JsonLogFileTool.append_log_entry(logPath, message, level=level, sourceName="application", entryDatetime=datetime(2026, 1, 1, hour, tzinfo=timezone.utc)) == True

        assert [entry["message"] for entry in JsonLogFileTool.read_log_entries(logPath, minimumLevel="WARNING")] == ["failure\nof the step 2"]
        assert [entry["message"] for entry in JsonLogFileTool.read_log_entries(logPath, startDatetime=datetime(2026, 1, 1, 9, tzinfo=timezone.utc), endDatetime=datetime(2026, 1, 1, 10, tzinfo=timezone.utc))] == ["step 1", "failure\nof the step 2"]
        assert JsonLogFileTool.read_log_summary(logPath)["levelCounts"]["INFO"] == 2

        # The log is too big: it becomes an archive and a new log begins
        assert JsonLogFileTool.is_log_rotation_needed(logPath, 50) == True
        assert JsonLogFileTool.rotate_log_file(logPath, maxArchives=2) == True
        assert JsonLogFileTool.append_log_entry(logPath, "new log") == True
        assert JsonLogFileTool.is_log_rotation_needed(logPath, 100_000) == False

        archives = JsonLogFileTool.get_log_archives(logPath)
        assert len(archives) == 1
        assert len(JsonLogFileTool.read_log_entries(archives[0])) == 4
        assert [entry["message"] for entry in JsonLogFileTool.read_log_entries(logPath)] == ["new log"]

    def test_scenario_shared_and_damaged_log(self):
        logPath = str(Path(self.tempDir.name) / "shared.jsonl")
        tools = [JsonLogFileTool(id=number) for number in range(1, 4)]

        for tool in tools:
            assert tool.append_log_entry(logPath, "ready", sourceName=f"tool {tool.id}") == True

        # The computer stops during the writing of an entry
        with open(logPath, "ab") as fileHandle:
            fileHandle.write(b"2026-01-01T00:0")

        assert tools[0].append_log_entry(logPath, "restarted", sourceName="tool 1") == True
        assert [entry["sourceName"] for entry in JsonLogFileTool.read_log_entries(logPath)] == ["tool 1", "tool 2", "tool 3", "tool 1"]
        assert JsonLogFileTool.read_log_entries(logPath, maxEntries=1)[0]["message"] == "restarted"
        assert JsonLogFileTool.read_log_summary(logPath)["damagedLineCount"] == 1

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceTool = JsonLogFileTool(**self.baseData)

        exportedDict = sourceTool.to_dict()
        exportedJson = sourceTool.to_json()
        exportedBytes = sourceTool.to_bytes()

        fromDictTool = JsonLogFileTool.__init_from_dict__(exportedDict)
        fromJsonTool = JsonLogFileTool.__init_from_json__(exportedJson)
        fromBytesTool = JsonLogFileTool.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictTool, fromJsonTool, fromBytesTool):
            assert isinstance(reconstructed, JsonLogFileTool)
            assert isinstance(reconstructed, JsonFileTool)
            assert isinstance(reconstructed, LogFileTool)
            assert isinstance(reconstructed, FileTool)
            assert isinstance(reconstructed, Tool)
            assert isinstance(reconstructed, MainClass)
            assert reconstructed.uuid == sourceTool.uuid
            assert reconstructed.isConform == True
            assert reconstructed.toolName == "JsonLogFileTool"

        targetTool = JsonLogFileTool(readOnly=False)
        assert targetTool.from_bytes(exportedBytes) == True
        assert targetTool == sourceTool

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        tool = JsonLogFileTool(**self.baseData)
        transmittedDict = tool.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedTool = JsonLogFileTool(readOnly=False)
        assert receivedTool.from_dict(transmittedDict) == True
        assert receivedTool.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["toolVersion"] = "9.9.9"
        tamperedTool = JsonLogFileTool(readOnly=False)
        assert tamperedTool.from_dict(tamperedDict) == True
        assert tamperedTool.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = JsonLogFileTool(**self.baseData)
            cloneTool = original.clone(readOnly=False)

            assert isinstance(cloneTool, JsonLogFileTool)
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
