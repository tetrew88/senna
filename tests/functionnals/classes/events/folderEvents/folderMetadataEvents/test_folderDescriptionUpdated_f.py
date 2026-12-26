"""extra import"""
import json
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderMetadataEvents.folderDescriptionUpdated import *

class Test_folderDescriptionUpdated_f(unittest.TestCase):
    """
        functional testing class of the FolderDescriptionUpdated

            test scenarios:
                1. FolderDescriptionUpdated lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (FolderDescriptionUpdated, FolderMetadataEvent, ClassEvent, FolderEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 2801,
            "metadataField": "description",
            "modifiedKeys": [],
            "targetFolderPath": "data/reports",
            "targetFolderName": "reports",
            "targetFolderSize": 100,
            "targetFolderFileCount": 12,
            "targetId": 42,
            "targetClassUuid": "desc-target-uuid-1234",
            "targetClassName": "SensorFolder",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 29001,
            "eventType": "folderMetadataEvent",
            "event": "Sensor node description updated",
            "subEvent": "descriptionEdited",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "FolderDescriptionUpdated",
            "description": "Folder description update notification event",
            "extraData": {"author": "operator_1"},
            "classId": 52,
            "classLevel": 1,
            "classCode": 0x323,
            "className": "FolderDescriptionUpdated",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Folder description updated event class",
            "tags": ["folder", "description", "metadata"],
            "sourceName": "metadata_tracker",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_folder_description_updated_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = FolderDescriptionUpdated(**self.baseData)
            assert evt.isConform == True
            assert evt.metadataField == "description"
            assert evt.targetId == 42

            targetInstance = Folder(id=195, readOnly=False, className="SystemFolder", classId=22, classCode=0x220, folderPath=str(Path(__file__).parent), includeContent=True)
            targetInstance.description = "Main living room thermostat"
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetFolderPath == targetInstance.folderPath
            assert evt.targetFolderName == targetInstance.folderName
            assert evt.targetFolderSize == targetInstance.folderSize
            assert evt.targetFolderFileCount == targetInstance.folderFileCount
            assert evt.targetId == 195
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"subEvent": "descriptionValidated", "processed": True}) == True
            assert evt.subEvent == "descriptionValidated"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"metadataField": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.metadataField = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = FolderDescriptionUpdated(**self.baseData)

        try:
            raise evt
        except FolderDescriptionUpdated as caughtEvent:
            assert caughtEvent.id == 2801
            assert caughtEvent.metadataField == "description"
            assert "metadataField: description" in str(caughtEvent)

        with self.assertRaises(FolderMetadataEvent):
            raise evt
        with self.assertRaises(ClassMetadataEvent):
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
        sourceEvt = FolderDescriptionUpdated(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = FolderDescriptionUpdated.__init_from_dict__(exportedDict)
        fromJsonEvt = FolderDescriptionUpdated.__init_from_json__(exportedJson)
        fromBytesEvt = FolderDescriptionUpdated.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, FolderDescriptionUpdated)
            assert isinstance(reconstructed, FolderMetadataEvent)
            assert isinstance(reconstructed, ClassMetadataEvent)
            assert isinstance(reconstructed, FolderEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.metadataField == "description"
            assert reconstructed.targetId == sourceEvt.targetId

        targetEvt = FolderDescriptionUpdated(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = FolderDescriptionUpdated(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = FolderDescriptionUpdated(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["description"] = "Tampered description"
        tamperedEvt = FolderDescriptionUpdated(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FolderDescriptionUpdated(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.description = "Updated description text"
            differences = original.diff(cloneEvt)
            assert differences["description"] == {
                "old": "Folder description update notification event",
                "new": "Updated description text"
            }


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderDescriptionUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="description_identity",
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
            eventType="folderMetadataEvent_identity",
            event="folder description updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderDescriptionUpdated_identity",
            description="instance of folder description updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderDescriptionUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder description updated event_identity",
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
                received = FolderDescriptionUpdated.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FolderDescriptionUpdated.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FolderDescriptionUpdated(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
