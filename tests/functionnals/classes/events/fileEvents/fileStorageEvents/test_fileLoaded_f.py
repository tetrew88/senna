"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileStorageEvents.fileLoaded import *

class Test_fileLoaded_f(unittest.TestCase):
    """
        functional testing class of the FileLoaded

            test scenarios:
                1. FileLoaded lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (FileLoaded, FileStorageEvent, ClassEvent, FileEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 4401,
            "storageName": "sqlite_store",
            "storageAction": "load",
            "targetFilePath": "data/report.txt",
            "targetFileName": "report.txt",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "loaded-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 45001,
            "eventType": "fileStorageEvent",
            "event": "Sensor node loaded from sqlite_store",
            "subEvent": "loadRestored",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "FileLoaded",
            "description": "File restoration notification event",
            "extraData": {"file": "senna.db"},
            "classId": 68,
            "classLevel": 1,
            "classCode": 0x339,
            "className": "FileLoaded",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "File loaded event class",
            "tags": ["file", "loaded", "storage"],
            "sourceName": "persistence_engine",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_file_loaded_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = FileLoaded(**self.baseData)
            assert evt.isConform == True
            assert evt.storageName == "sqlite_store"
            assert evt.storageAction == "load"

            targetInstance = File(id=320, readOnly=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetFilePath == targetInstance.filePath
            assert evt.targetFileName == targetInstance.fileName
            assert evt.targetFileSize == targetInstance.fileSize
            assert evt.targetFileChecksum == targetInstance.fileChecksum
            assert evt.targetId == 320
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"storageName": "backup_store", "processed": True}) == True
            assert evt.storageName == "backup_store"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"storageName": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.storageName = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = FileLoaded(**self.baseData)

        try:
            raise evt
        except FileLoaded as caughtEvent:
            assert caughtEvent.id == 4401
            assert caughtEvent.storageAction == "load"
            assert "storageAction: load" in str(caughtEvent)

        with self.assertRaises(FileStorageEvent):
            raise evt
        with self.assertRaises(ClassStorageEvent):
            raise evt
        with self.assertRaises(FileEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = FileLoaded(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = FileLoaded.__init_from_dict__(exportedDict)
        fromJsonEvt = FileLoaded.__init_from_json__(exportedJson)
        fromBytesEvt = FileLoaded.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, FileLoaded)
            assert isinstance(reconstructed, FileStorageEvent)
            assert isinstance(reconstructed, ClassStorageEvent)
            assert isinstance(reconstructed, FileEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.storageName == sourceEvt.storageName
            assert reconstructed.storageAction == "load"

        targetEvt = FileLoaded(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = FileLoaded(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = FileLoaded(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["storageName"] = "rogue_store"
        tamperedEvt = FileLoaded(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FileLoaded(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.storageName = "archive_store"
            differences = original.diff(cloneEvt)
            assert differences["storageName"] == {"old": "sqlite_store", "new": "archive_store"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileLoaded(
            storageName="_identity",
            storageAction="load_identity",
            targetFilePath="_identity",
            targetFileName="_identity",
            targetFileSize=1,
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileStorageEvent_identity",
            event="file loaded_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileLoaded_identity",
            description="instance of file loaded event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLoaded_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file loaded event_identity",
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
                received = FileLoaded.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FileLoaded.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FileLoaded(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
