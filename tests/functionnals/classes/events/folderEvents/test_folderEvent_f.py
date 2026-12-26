"""extra import"""
import json
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderEvent import *

class Test_folderEvent_f(unittest.TestCase):
    """
        functional testing class of the FolderEvent

            test scenarios:
                1. FolderEvent lifecycle & target folder binding via set_target_from_folder()
                2. Exception raising & multiple inheritance catching behavior (FolderEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 2001,
            "targetFolderPath": "data/sensor",
            "targetFolderName": "sensor",
            "targetFolderSize": 100,
            "targetFolderFileCount": 12,
            "targetId": 42,
            "targetClassUuid": "folder-event-target-uuid-1234",
            "targetClassName": "SensorFolder",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 20001,
            "eventType": "folderEvent",
            "event": "Meta event tracking class sensor",
            "subEvent": "eventObserved",
            "eventCode": 100,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "FolderEvent",
            "description": "Folder event notification",
            "extraData": {"observer": "audit_bus"},
            "classId": 200,
            "classLevel": 1,
            "classCode": 0x600,
            "className": "FolderEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Folder event class",
            "tags": ["folder", "meta", "observer"],
            "sourceName": "event_bus",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_folder_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = FolderEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.targetFolderSize == 100

            targetEvt = Folder(id=77, className="SystemFolder", classId=30, classCode=0x300, folderPath=str(Path(__file__).parent), includeContent=True, readOnly=False)
            assert evt.set_target_from_folder(targetEvt) == True
            assert evt.targetId == 77
            assert evt.targetClassUuid == targetEvt.uuid
            assert evt.targetClassName == "SystemFolder"
            assert evt.targetFolderPath == targetEvt.folderPath
            assert evt.targetFolderName == targetEvt.folderName
            assert evt.targetFolderSize == targetEvt.folderSize
            assert evt.targetFolderFileCount == targetEvt.folderFileCount

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"targetFolderName": "system scanner ready", "processed": True}) == True
            assert evt.targetFolderName == "system scanner ready"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_folder(targetEvt) == False
        assert evt.update({"targetFolderName": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.targetFolderName = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_inheritance_catching(self):
        evt = FolderEvent(**self.baseData)

        try:
            raise evt
        except FolderEvent as caughtEvt:
            assert caughtEvt.id == 2001
            assert caughtEvt.targetFolderSize == 100
            assert "targetFolderSize: 100" in str(caughtEvt)

        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = FolderEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = FolderEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = FolderEvent.__init_from_json__(exportedJson)
        fromBytesEvt = FolderEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, FolderEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Event)
            assert reconstructed.uuid == sourceEvt.uuid
            assert reconstructed.isConform == True
            assert reconstructed.targetFolderSize == 100
            assert reconstructed.targetClassUuid == "folder-event-target-uuid-1234"

        targetEvt = FolderEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = FolderEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = FolderEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetFolderSize"] = 999
        tamperedEvt = FolderEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FolderEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.targetFolderName = "class sensor updated"
            differences = original.diff(cloneEvt)
            assert differences["targetFolderName"] == {"old": "sensor", "new": "class sensor updated"}