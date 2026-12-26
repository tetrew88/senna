"""extra import"""
import json
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderTimeToLiveUpdated import *

class Test_folderTimeToLiveUpdated_f(unittest.TestCase):
    """
        functional testing class of the FolderTimeToLiveUpdated

            test scenarios:
                1. FolderTimeToLiveUpdated lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (FolderTimeToLiveUpdated, FolderLifeCycleEvent, ClassEvent, FolderEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 4501,
            "oldTimeToLive": 60,
            "newTimeToLive": 600,
            "targetFolderPath": "data/reports",
            "targetFolderName": "reports",
            "targetFolderSize": 100,
            "targetFolderFileCount": 12,
            "targetId": 42,
            "targetClassUuid": "ttl-updated-target-uuid-1234",
            "targetClassName": "SensorFolder",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 46001,
            "eventType": "folderLifeCycleEvent",
            "event": "Sensor node timeToLive updated",
            "subEvent": "ttlExtended",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "FolderTimeToLiveUpdated",
            "description": "Folder TTL modification notification event",
            "extraData": {"policy": "extended_retention"},
            "classId": 69,
            "classLevel": 1,
            "classCode": 0x340,
            "className": "FolderTimeToLiveUpdated",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Folder time to live updated event class",
            "tags": ["folder", "ttl", "updated", "lifecycle"],
            "sourceName": "ttl_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_folder_ttl_updated_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = FolderTimeToLiveUpdated(**self.baseData)
            assert evt.isConform == True
            assert evt.oldTimeToLive == 60
            assert evt.newTimeToLive == 600

            targetInstance = Folder(id=330, readOnly=False, className="SystemFolder", classId=22, classCode=0x220, folderPath=str(Path(__file__).parent), includeContent=True, timeToLive=120)
            oldTtl = targetInstance.timeToLive
            targetInstance.timeToLive = 900
            newTtl = targetInstance.timeToLive

            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetFolderPath == targetInstance.folderPath
            assert evt.targetFolderName == targetInstance.folderName
            assert evt.targetFolderSize == targetInstance.folderSize
            assert evt.targetFolderFileCount == targetInstance.folderFileCount
            assert evt.update({"oldTimeToLive": oldTtl, "newTimeToLive": newTtl}) == True
            assert evt.targetId == 330
            assert evt.oldTimeToLive == 120
            assert evt.newTimeToLive == 900

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"newTimeToLive": 0}) == False
        with self.assertRaises(PermissionError):
            evt.newTimeToLive = 0

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = FolderTimeToLiveUpdated(**self.baseData)

        try:
            raise evt
        except FolderTimeToLiveUpdated as caughtEvent:
            assert caughtEvent.id == 4501
            assert caughtEvent.newTimeToLive == 600
            assert "newTimeToLive: 600" in str(caughtEvent)

        with self.assertRaises(FolderLifeCycleEvent):
            raise evt
        with self.assertRaises(ClassLifeCycleEvent):
            raise evt
        with self.assertRaises(FolderEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = FolderTimeToLiveUpdated(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = FolderTimeToLiveUpdated.__init_from_dict__(exportedDict)
        fromJsonEvt = FolderTimeToLiveUpdated.__init_from_json__(exportedJson)
        fromBytesEvt = FolderTimeToLiveUpdated.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, FolderTimeToLiveUpdated)
            assert isinstance(reconstructed, FolderLifeCycleEvent)
            assert isinstance(reconstructed, ClassLifeCycleEvent)
            assert isinstance(reconstructed, FolderEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.oldTimeToLive == sourceEvt.oldTimeToLive
            assert reconstructed.newTimeToLive == sourceEvt.newTimeToLive

        targetEvt = FolderTimeToLiveUpdated(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = FolderTimeToLiveUpdated(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = FolderTimeToLiveUpdated(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["newTimeToLive"] = 0
        tamperedEvt = FolderTimeToLiveUpdated(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FolderTimeToLiveUpdated(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.newTimeToLive = 1200
            differences = original.diff(cloneEvt)
            assert differences["newTimeToLive"] == {"old": 600, "new": 1200}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderTimeToLiveUpdated(
            oldTimeToLive=1,
            newTimeToLive=1,
            targetFolderPath="_identity",
            targetFolderName="_identity",
            targetFolderSize=1,
            targetFolderFileCount=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="folderLifeCycleEvent_identity",
            event="folder time to live updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderTimeToLiveUpdated_identity",
            description="instance of folder time to live updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderTimeToLiveUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder time to live updated event_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_scenario_transmission_then_clone(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()

        received = source

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FolderTimeToLiveUpdated.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FolderTimeToLiveUpdated.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FolderTimeToLiveUpdated(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
