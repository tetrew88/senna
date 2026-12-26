"""extra import"""
import json
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderConformityChecked import *

class Test_folderConformityChecked_f(unittest.TestCase):
    """
        functional testing class of the FolderConformityChecked

            test scenarios:
                1. FolderConformityChecked lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (FolderConformityChecked, FolderStateChanged, FolderStateEvent, ClassEvent, FolderEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 3501,
            "stateName": "isConform",
            "oldState": "False",
            "newState": "True",
            "targetFolderPath": "data/reports",
            "targetFolderName": "reports",
            "targetFolderSize": 100,
            "targetFolderFileCount": 12,
            "targetId": 42,
            "targetClassUuid": "conformity-target-uuid-1234",
            "targetClassName": "SensorFolder",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 36001,
            "eventType": "folderStateEvent",
            "event": "Sensor node conformity validated",
            "subEvent": "conformityPassed",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "FolderConformityChecked",
            "description": "Folder conformity validation notification event",
            "extraData": {"validator": "core_guard"},
            "classId": 59,
            "classLevel": 1,
            "classCode": 0x330,
            "className": "FolderConformityChecked",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Folder conformity checked event class",
            "tags": ["folder", "conformity", "state"],
            "sourceName": "conformity_validator",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_folder_conformity_checked_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = FolderConformityChecked(**self.baseData)
            assert evt.isConform == True
            assert evt.stateName == "isConform"
            assert evt.oldState == "False"
            assert evt.newState == "True"

            targetInstance = Folder(id=230, readOnly=False, className="SystemFolder", classId=22, classCode=0x220, folderPath=str(Path(__file__).parent), includeContent=True)
            assert targetInstance.check_conformity() == True
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetFolderPath == targetInstance.folderPath
            assert evt.targetFolderName == targetInstance.folderName
            assert evt.targetFolderSize == targetInstance.folderSize
            assert evt.targetFolderFileCount == targetInstance.folderFileCount
            assert evt.targetId == 230
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"oldState": "True", "newState": "False", "processed": True}) == True
            assert evt.oldState == "True"
            assert evt.newState == "False"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"newState": "True"}) == False
        with self.assertRaises(PermissionError):
            evt.newState = "True"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = FolderConformityChecked(**self.baseData)

        try:
            raise evt
        except FolderConformityChecked as caughtEvent:
            assert caughtEvent.id == 3501
            assert caughtEvent.stateName == "isConform"
            assert "stateName: isConform" in str(caughtEvent)

        with self.assertRaises(FolderStateChanged):
            raise evt
        with self.assertRaises(FolderStateEvent):
            raise evt
        with self.assertRaises(ClassStateEvent):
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
        sourceEvt = FolderConformityChecked(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = FolderConformityChecked.__init_from_dict__(exportedDict)
        fromJsonEvt = FolderConformityChecked.__init_from_json__(exportedJson)
        fromBytesEvt = FolderConformityChecked.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, FolderConformityChecked)
            assert isinstance(reconstructed, FolderStateChanged)
            assert isinstance(reconstructed, FolderStateEvent)
            assert reconstructed.isConform == True
            assert reconstructed.stateName == "isConform"
            assert reconstructed.oldState == "False"
            assert reconstructed.newState == "True"

        targetEvt = FolderConformityChecked(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = FolderConformityChecked(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = FolderConformityChecked(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["newState"] = "False"
        tamperedEvt = FolderConformityChecked(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FolderConformityChecked(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.newState = "False"
            differences = original.diff(cloneEvt)
            assert differences["newState"] == {"old": "True", "new": "False"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderConformityChecked(
            stateName="isConform_identity",
            oldState="False_identity",
            newState="True_identity",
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
            eventType="folderStateEvent_identity",
            event="folder conformity checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderConformityChecked_identity",
            description="instance of folder conformity checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderConformityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder conformity checked event_identity",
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
                received = FolderConformityChecked.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FolderConformityChecked.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FolderConformityChecked(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
