"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileEvent import *

class Test_fileEvent_f(unittest.TestCase):
    """
        functional testing class of the FileEvent

            test scenarios:
                1. FileEvent lifecycle & target file binding via set_target_from_file()
                2. Exception raising & multiple inheritance catching behavior (FileEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 2001,
            "targetFilePath": "data/sensor.txt",
            "targetFileName": "sensor.txt",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "file-event-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 20001,
            "eventType": "fileEvent",
            "event": "Meta event tracking class sensor",
            "subEvent": "eventObserved",
            "eventCode": 100,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "FileEvent",
            "description": "File event notification",
            "extraData": {"observer": "audit_bus"},
            "classId": 200,
            "classLevel": 1,
            "classCode": 0x600,
            "className": "FileEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "File event class",
            "tags": ["file", "meta", "observer"],
            "sourceName": "event_bus",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_file_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = FileEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.targetFileSize == 100

            targetEvt = File(id=77, className="SystemFile", classId=30, classCode=0x300, filePath=__file__, readOnly=False)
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
        evt = FileEvent(**self.baseData)

        try:
            raise evt
        except FileEvent as caughtEvt:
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
        sourceEvt = FileEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = FileEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = FileEvent.__init_from_json__(exportedJson)
        fromBytesEvt = FileEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, FileEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.uuid == sourceEvt.uuid
            assert reconstructed.isConform == True
            assert reconstructed.targetFileSize == 100
            assert reconstructed.targetClassUuid == "file-event-target-uuid-1234"

        targetEvt = FileEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = FileEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = FileEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetFileSize"] = 999
        tamperedEvt = FileEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FileEvent(**self.baseData)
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
            assert differences["targetFileName"] == {"old": "sensor.txt", "new": "class sensor updated"}