"""extra import"""
import json
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderComparisonEvents.folderComparisonEvent import *

class Test_folderComparisonEvent_f(unittest.TestCase):
    """
        functional testing class of the FolderComparisonEvent

            test scenarios:
                1. FolderComparisonEvent lifecycle & dual instance binding (set_target_from_instance + set_compared_from_instance)
                2. Exception raising & hierarchical catching behavior (FolderComparisonEvent, ClassEvent, FolderEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 3101,
            "comparedId": 43,
            "comparedClassUuid": "compared-target-uuid-5678",
            "comparedClassName": "SensorFolder",
            "comparedClassId": 15,
            "comparedClassCode": 0x150,
            "targetFolderPath": "data/reports",
            "targetFolderName": "reports",
            "targetFolderSize": 100,
            "targetFolderFileCount": 12,
            "targetId": 42,
            "targetClassUuid": "primary-target-uuid-1234",
            "targetClassName": "SensorFolder",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 32001,
            "eventType": "folderComparisonEvent",
            "event": "Sensor node instances compared",
            "subEvent": "auditComparison",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "FolderComparisonEvent",
            "description": "Folder comparison base event",
            "extraData": {"operator": "audit_service"},
            "classId": 55,
            "classLevel": 1,
            "classCode": 0x326,
            "className": "FolderComparisonEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Folder comparison event class",
            "tags": ["folder", "comparison", "audit"],
            "sourceName": "comparison_engine",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_folder_comparison_event_lifecycle_and_dual_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = FolderComparisonEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.targetId == 42
            assert evt.comparedId == 43

            firstInstance = Folder(id=60, readOnly=False, className="SystemFolder", classId=22, classCode=0x220, folderPath=str(Path(__file__).parent), includeContent=True)
            secondInstance = Folder(id=61, readOnly=False, className="SystemFolder", classId=22, classCode=0x220, folderPath=str(Path(__file__).parent), includeContent=True)

            assert evt.set_target_from_instance(firstInstance) == True
            assert evt.targetFolderPath == secondInstance.folderPath
            assert evt.targetFolderName == secondInstance.folderName
            assert evt.targetFolderSize == secondInstance.folderSize
            assert evt.targetFolderFileCount == secondInstance.folderFileCount
            assert evt.set_compared_from_instance(secondInstance) == True
            assert evt.targetId == 60
            assert evt.targetClassUuid == firstInstance.uuid
            assert evt.comparedId == 61
            assert evt.comparedClassUuid == secondInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"comparedId": 62, "processed": True}) == True
            assert evt.comparedId == 62
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(firstInstance) == False
        assert evt.set_compared_from_instance(secondInstance) == False
        assert evt.update({"comparedId": 999}) == False
        with self.assertRaises(PermissionError):
            evt.comparedId = 999

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = FolderComparisonEvent(**self.baseData)

        try:
            raise evt
        except FolderComparisonEvent as caughtEvent:
            assert caughtEvent.id == 3101
            assert caughtEvent.comparedId == 43
            assert "comparedId: 43" in str(caughtEvent)

        with self.assertRaises(ClassComparisonEvent):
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
        sourceEvt = FolderComparisonEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = FolderComparisonEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = FolderComparisonEvent.__init_from_json__(exportedJson)
        fromBytesEvt = FolderComparisonEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, FolderComparisonEvent)
            assert isinstance(reconstructed, ClassComparisonEvent)
            assert isinstance(reconstructed, FolderEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.comparedId == sourceEvt.comparedId
            assert reconstructed.comparedClassUuid == sourceEvt.comparedClassUuid
            assert reconstructed.targetId == sourceEvt.targetId

        targetEvt = FolderComparisonEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = FolderComparisonEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = FolderComparisonEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["comparedId"] = 999
        tamperedEvt = FolderComparisonEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FolderComparisonEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.comparedId = 88
            differences = original.diff(cloneEvt)
            assert differences["comparedId"] == {"old": 43, "new": 88}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderComparisonEvent(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="folderComparisonEvent_identity",
            event="folder comparison event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderComparisonEvent_identity",
            description="instance of folder comparison event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderComparisonEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder comparison event_identity",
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
                received = FolderComparisonEvent.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FolderComparisonEvent.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FolderComparisonEvent(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
