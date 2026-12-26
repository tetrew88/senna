"""extra import"""
import json
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderAccessEvents.folderChecksumVerified import *

class Test_folderChecksumVerified_f(unittest.TestCase):
    """
        functional testing class of the FolderChecksumVerified

            test scenarios:
                1. FolderChecksumVerified lifecycle & automated verification via verify_instance_checksum()
                2. Exception raising & hierarchical catching behavior (FolderChecksumVerified, FolderAccessEvent, ClassEvent, FolderEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 3901,
            "isValid": False,
            "accessorName": "integrity_daemon",
            "accessType": "verify",
            "targetFolderPath": "data/reports",
            "targetFolderName": "reports",
            "targetFolderSize": 100,
            "targetFolderFileCount": 12,
            "targetId": 42,
            "targetClassUuid": "checksum-target-uuid-1234",
            "targetClassName": "SensorFolder",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 40001,
            "eventType": "folderAccessEvent",
            "event": "Sensor node checksum verified",
            "subEvent": "sha256Check",
            "eventCode": 200,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FolderChecksumVerified",
            "description": "Folder checksum verification notification event",
            "extraData": {"algorithm": "sha256"},
            "classId": 63,
            "classLevel": 1,
            "classCode": 0x334,
            "className": "FolderChecksumVerified",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Folder checksum verified event class",
            "tags": ["folder", "checksum", "verified", "access"],
            "sourceName": "integrity_guard",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_folder_checksum_verified_lifecycle_and_verification(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = FolderChecksumVerified(**self.baseData)
            assert evt.isConform == True
            assert evt.isValid == False

            targetInstance = Folder(id=270, readOnly=False, className="SystemFolder", classId=22, classCode=0x220, folderPath=str(Path(__file__).parent), includeContent=True)
            expectedHash = targetInstance.checksum

            assert evt.verify_instance_checksum(targetInstance, expectedHash) == True
            assert evt.targetFolderPath == targetInstance.folderPath
            assert evt.targetFolderName == targetInstance.folderName
            assert evt.targetFolderSize == targetInstance.folderSize
            assert evt.targetFolderFileCount == targetInstance.folderFileCount
            assert evt.isValid == True
            assert evt.targetId == 270

            targetInstance.priority = 3
            assert evt.verify_instance_checksum(targetInstance, expectedHash) == True
            assert evt.isValid == False

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True

        assert evt.lock() == True
        assert evt.verify_instance_checksum(targetInstance, expectedHash) == False
        with self.assertRaises(PermissionError):
            evt.isValid = True
        assert evt.unlock() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = FolderChecksumVerified(**self.baseData)

        try:
            raise evt
        except FolderChecksumVerified as caughtEvent:
            assert caughtEvent.id == 3901
            assert caughtEvent.isValid == False
            assert "isValid: False" in str(caughtEvent)

        with self.assertRaises(FolderAccessEvent):
            raise evt
        with self.assertRaises(ClassAccessEvent):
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
        sourceEvt = FolderChecksumVerified(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = FolderChecksumVerified.__init_from_dict__(exportedDict)
        fromJsonEvt = FolderChecksumVerified.__init_from_json__(exportedJson)
        fromBytesEvt = FolderChecksumVerified.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, FolderChecksumVerified)
            assert isinstance(reconstructed, FolderAccessEvent)
            assert isinstance(reconstructed, ClassAccessEvent)
            assert isinstance(reconstructed, FolderEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.isValid == sourceEvt.isValid

        targetEvt = FolderChecksumVerified(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = FolderChecksumVerified(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = FolderChecksumVerified(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["isValid"] = True
        tamperedEvt = FolderChecksumVerified(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FolderChecksumVerified(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.isValid = True
            differences = original.diff(cloneEvt)
            assert differences["isValid"] == {"old": False, "new": True}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderChecksumVerified(
            isValid=False,
            accessorName="_identity",
            accessType="verify_identity",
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
            eventType="folderAccessEvent_identity",
            event="folder checksum verified_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderChecksumVerified_identity",
            description="instance of folder checksum verified event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderChecksumVerified_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder checksum verified event_identity",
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
                received = FolderChecksumVerified.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FolderChecksumVerified.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FolderChecksumVerified(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
