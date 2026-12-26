"""extra import"""
import json
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderSerializationEvents.folderSerialized import *

class Test_folderSerialized_f(unittest.TestCase):
    """
        functional testing class of the FolderSerialized

            test scenarios:
                1. FolderSerialized lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (FolderSerialized, FolderSerializationEvent, ClassEvent, FolderEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 1401,
            "serializationFormat": "json",
            "targetFolderPath": "data/reports",
            "targetFolderName": "reports",
            "targetFolderSize": 100,
            "targetFolderFileCount": 12,
            "targetId": 42,
            "targetClassUuid": "serialized-target-uuid-1234",
            "targetClassName": "SensorFolder",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 15001,
            "eventType": "folderSerialized",
            "event": "Sensor node instance serialized",
            "subEvent": "nodeExportedToJson",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "FolderSerialized",
            "description": "Folder serialization notification event",
            "extraData": {"encoding": "utf-8", "payloadSize": 512},
            "classId": 38,
            "classLevel": 1,
            "classCode": 0x309,
            "className": "FolderSerialized",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Folder serialized event class",
            "tags": ["folder", "serialized", "transport"],
            "sourceName": "serializer_service",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_folder_serialized_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = FolderSerialized(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 1401
            assert evt.serializationFormat == "json"
            assert evt.targetId == 42

            serializedInstance = Folder(id=125, className="SystemFolder", classId=22, classCode=0x220, folderPath=str(Path(__file__).parent), includeContent=True)
            assert evt.set_target_from_instance(serializedInstance) == True
            assert evt.targetFolderPath == serializedInstance.folderPath
            assert evt.targetFolderName == serializedInstance.folderName
            assert evt.targetFolderSize == serializedInstance.folderSize
            assert evt.targetFolderFileCount == serializedInstance.folderFileCount
            assert evt.targetId == 125
            assert evt.targetClassUuid == serializedInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"serializationFormat": "bytes", "processed": True}) == True
            assert evt.serializationFormat == "bytes"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(serializedInstance) == False
        assert evt.update({"serializationFormat": "dict"}) == False
        with self.assertRaises(PermissionError):
            evt.serializationFormat = "dict"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = FolderSerialized(**self.baseData)

        try:
            raise evt
        except FolderSerialized as caughtEvent:
            assert caughtEvent.id == 1401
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
        sourceEvt = FolderSerialized(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = FolderSerialized.__init_from_dict__(exportedDict)
        fromJsonEvt = FolderSerialized.__init_from_json__(exportedJson)
        fromBytesEvt = FolderSerialized.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, FolderSerialized)
            assert isinstance(reconstructed, FolderSerializationEvent)
            assert isinstance(reconstructed, ClassSerializationEvent)
            assert isinstance(reconstructed, FolderEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.serializationFormat == sourceEvt.serializationFormat
            assert reconstructed.targetId == sourceEvt.targetId

        targetEvt = FolderSerialized(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = FolderSerialized(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = FolderSerialized(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["serializationFormat"] = "bytes"
        tamperedEvt = FolderSerialized(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FolderSerialized(**self.baseData)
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
        return FolderSerialized(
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
            event="folder serialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderSerialized_identity",
            description="instance of folder serialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderSerialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder serialized event_identity",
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
                received = FolderSerialized.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FolderSerialized.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FolderSerialized(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
