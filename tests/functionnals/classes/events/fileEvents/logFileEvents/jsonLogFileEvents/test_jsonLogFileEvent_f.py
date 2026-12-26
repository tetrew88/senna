"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileEvent import *

class Test_jsonLogFileEvent_f(unittest.TestCase):
    """
        functional testing class of the JsonLogFileEvent

            test scenarios:
                1. JsonLogFileEvent lifecycle & target file binding via set_target_from_file()
                2. Exception raising & multiple inheritance catching behavior (JsonLogFileEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 2001,
            "targetJsonIsValid": True,
            "targetJsonRootType": "lines",
            "targetJsonLength": 2,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/sensor.log",
            "targetFileName": "sensor.log",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "file-event-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 20001,
            "eventType": "jsonLogFileEvent",
            "event": "Meta event tracking class sensor",
            "subEvent": "eventObserved",
            "eventCode": 100,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "JsonLogFileEvent",
            "description": "Json log file event notification",
            "extraData": {"observer": "audit_bus"},
            "classId": 200,
            "classLevel": 1,
            "classCode": 0x600,
            "className": "JsonLogFileEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Json log file event class",
            "tags": ["file", "json", "meta", "observer"],
            "sourceName": "event_bus",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_json_file_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = JsonLogFileEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.targetFileSize == 100

            targetEvt = JsonLogFile(id=77, className="SystemFile", classId=30, classCode=0x300, filePath=__file__, readOnly=False)
            assert evt.set_target_from_file(targetEvt) == True
            assert evt.targetId == 77
            assert evt.targetClassUuid == targetEvt.uuid
            assert evt.targetClassName == "SystemFile"
            assert evt.targetFilePath == targetEvt.filePath
            assert evt.targetFileName == targetEvt.fileName
            assert evt.targetFileSize == targetEvt.fileSize
            assert evt.targetFileChecksum == targetEvt.fileChecksum

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"targetFileName": "system scanner ready", "processed": True}) == True
            assert evt.targetFileName == "system scanner ready"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_file(targetEvt) == False
        assert evt.update({"targetFileName": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.targetFileName = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_inheritance_catching(self):
        evt = JsonLogFileEvent(**self.baseData)

        try:
            raise evt
        except JsonLogFileEvent as caughtEvt:
            assert caughtEvt.id == 2001
            assert caughtEvt.targetFileSize == 100
            assert "targetFileSize: 100" in str(caughtEvt)

        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = JsonLogFileEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = JsonLogFileEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = JsonLogFileEvent.__init_from_json__(exportedJson)
        fromBytesEvt = JsonLogFileEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, JsonLogFileEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.uuid == sourceEvt.uuid
            assert reconstructed.isConform == True
            assert reconstructed.targetFileSize == 100
            assert reconstructed.targetClassUuid == "file-event-target-uuid-1234"

        targetEvt = JsonLogFileEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = JsonLogFileEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = JsonLogFileEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetFileSize"] = 999
        tamperedEvt = JsonLogFileEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = JsonLogFileEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.targetFileName = "class sensor updated"
            differences = original.diff(cloneEvt)
            assert differences["targetFileName"] == {"old": "sensor.log", "new": "class sensor updated"}


    """json scenarios"""
    def test_scenario_real_json_lines_valid_then_broken_then_repaired(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal été.log")
            targetFile = JsonLogFile(filePath=filePath, readOnly=False)
            instance = JsonLogFileEvent(readOnly=False)

            assert JsonLogFileTool.append_log_entry(filePath, "démarrage", extraData={"zone": "été"}) == True
            validContent = FileTool.read_file(filePath)

            for content, isValid, rootType, length in [
                (validContent, True, "lines", 1),
                (validContent + '{"level": \n', False, "lines", 1),
                (validContent + validContent, True, "lines", 2),
                ("", True, "lines", 0),
            ]:
                assert FileTool.write_file(filePath, content) == True
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = JsonLogFileEvent.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetJsonIsValid == isValid
                assert received.targetJsonRootType == rootType
                assert received.targetJsonLength == length


    """log scenarios"""
    def test_scenario_real_log_filled_then_damaged_then_not_analyzed(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal été.log")
            targetFile = JsonLogFile(filePath=filePath, readOnly=False)
            instance = JsonLogFileEvent(readOnly=False)

            for step, isValid, entryCount, damagedLineCount in [
                ("file not found", False, -1, -1),
                ("first entry", True, 1, 0),
                ("second entry", True, 2, 0),
                ("damaged line", False, 2, 1),
                ("log not analyzed", False, -1, -1),
            ]:
                if step in ("first entry", "second entry"):
                    assert JsonLogFileTool.append_log_entry(filePath, "démarrage réussi", level="INFO", sourceName="capteur") == True
                elif step == "damaged line":
                    assert FileTool.append_file(filePath, "ligne abîmée\n") == True
                elif step == "log not analyzed":
                    targetFile.includeChecksum = False

                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = JsonLogFileEvent.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetLogIsValid == isValid
                assert received.targetLogEntryCount == entryCount
                assert received.targetLogDamagedLineCount == damagedLineCount