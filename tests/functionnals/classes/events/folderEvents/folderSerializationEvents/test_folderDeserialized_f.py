"""extra import"""
import json
import unittest

"""extra import"""
import json
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderSerializationEvents.folderDeserialized import *


class Test_folderDeserialized_f(unittest.TestCase):
    """
        functional testing class of the FolderDeserialized

            test scenarios:
                1. FolderDeserialized lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (FolderDeserialized, FolderSerializationEvent, ClassEvent, FolderEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 1501,
            "serializationFormat": "json",
            "targetFolderPath": "data/reports",
            "targetFolderName": "reports",
            "targetFolderSize": 100,
            "targetFolderFileCount": 12,
            "targetId": 42,
            "targetClassUuid": "deserialized-target-uuid-1234",
            "targetClassName": "SensorFolder",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 16001,
            "eventType": "folderDeserialized",
            "event": "Sensor node instance deserialized",
            "subEvent": "nodeImportedFromJson",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "FolderDeserialized",
            "description": "Folder deserialization notification event",
            "extraData": {"encoding": "utf-8", "source": "network_socket"},
            "classId": 39,
            "classLevel": 1,
            "classCode": 0x310,
            "className": "FolderDeserialized",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Folder deserialized event class",
            "tags": ["folder", "deserialized", "transport"],
            "sourceName": "deserializer_service",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_folder_deserialized_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = FolderDeserialized(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 1501
            assert evt.serializationFormat == "json"
            assert evt.targetId == 42

            deserializedInstance = Folder(id=130, className="SystemFolder", classId=22, classCode=0x220, folderPath=str(Path(__file__).parent), includeContent=True)
            assert evt.set_target_from_instance(deserializedInstance) == True
            assert evt.targetFolderPath == deserializedInstance.folderPath
            assert evt.targetFolderName == deserializedInstance.folderName
            assert evt.targetFolderSize == deserializedInstance.folderSize
            assert evt.targetFolderFileCount == deserializedInstance.folderFileCount
            assert evt.targetId == 130
            assert evt.targetClassUuid == deserializedInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"serializationFormat": "bytes", "processed": True}) == True
            assert evt.serializationFormat == "bytes"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(deserializedInstance) == False
        assert evt.update({"serializationFormat": "dict"}) == False
        with self.assertRaises(PermissionError):
            evt.serializationFormat = "dict"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = FolderDeserialized(**self.baseData)

        try:
            raise evt
        except FolderDeserialized as caughtEvent:
            assert caughtEvent.id == 1501
            assert caughtEvent.serializationFormat == "json"
            assert "serializationFormat: json" in str(caughtEvent)

        with self.assertRaises(FolderSerializationEvent):
            raise evt
        with self.assertRaises(ClassSerializationEvent):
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
        sourceEvt = FolderDeserialized(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = FolderDeserialized.__init_from_dict__(exportedDict)
        fromJsonEvt = FolderDeserialized.__init_from_json__(exportedJson)
        fromBytesEvt = FolderDeserialized.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, FolderDeserialized)
            assert isinstance(reconstructed, FolderSerializationEvent)
            assert isinstance(reconstructed, ClassSerializationEvent)
            assert isinstance(reconstructed, FolderEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.serializationFormat == sourceEvt.serializationFormat
            assert reconstructed.targetId == sourceEvt.targetId

        targetEvt = FolderDeserialized(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = FolderDeserialized(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = FolderDeserialized(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["serializationFormat"] = "bytes"
        tamperedEvt = FolderDeserialized(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FolderDeserialized(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.serializationFormat = "dict"
            differences = original.diff(cloneEvt)
            assert differences["serializationFormat"] == {"old": "json", "new": "dict"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderDeserialized(
            serializationFormat="json_identity",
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
            eventType="folderSerializationEvent_identity",
            event="folder deserialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderDeserialized_identity",
            description="instance of folder deserialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderDeserialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder deserialized event_identity",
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
                received = FolderDeserialized.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FolderDeserialized.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FolderDeserialized(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
