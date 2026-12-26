"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStorageEvents.classLoaded import *

class Test_classLoaded_f(unittest.TestCase):
    """
        functional testing class of the ClassLoaded

            test scenarios:
                1. ClassLoaded lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassLoaded, ClassStorageEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 4401,
            "storageName": "sqlite_store",
            "storageAction": "load",
            "targetId": 42,
            "targetClassUuid": "loaded-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 45001,
            "eventType": "classStorageEvent",
            "event": "Sensor node loaded from sqlite_store",
            "subEvent": "loadRestored",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassLoaded",
            "description": "Class restoration notification event",
            "extraData": {"file": "senna.db"},
            "classId": 68,
            "classLevel": 1,
            "classCode": 0x339,
            "className": "ClassLoaded",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class loaded event class",
            "tags": ["class", "loaded", "storage"],
            "sourceName": "persistence_engine",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_loaded_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassLoaded(**self.baseData)
            assert evt.isConform == True
            assert evt.storageName == "sqlite_store"
            assert evt.storageAction == "load"

            targetInstance = MainClass(id=320, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            assert evt.set_target_from_instance(targetInstance) == True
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
        evt = ClassLoaded(**self.baseData)

        try:
            raise evt
        except ClassLoaded as caughtEvent:
            assert caughtEvent.id == 4401
            assert caughtEvent.storageAction == "load"
            assert "storageAction: load" in str(caughtEvent)

        with self.assertRaises(ClassStorageEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ClassLoaded(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassLoaded.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassLoaded.__init_from_json__(exportedJson)
        fromBytesEvt = ClassLoaded.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassLoaded)
            assert isinstance(reconstructed, ClassStorageEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.storageName == sourceEvt.storageName
            assert reconstructed.storageAction == "load"

        targetEvt = ClassLoaded(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassLoaded(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassLoaded(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["storageName"] = "rogue_store"
        tamperedEvt = ClassLoaded(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassLoaded(**self.baseData)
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
        return ClassLoaded(
            storageName="_identity",
            storageAction="load_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classStorageEvent_identity",
            event="class loaded_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassLoaded_identity",
            description="instance of class loaded event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassLoaded_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class loaded event_identity",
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
                received = ClassLoaded.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = ClassLoaded.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = ClassLoaded(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
