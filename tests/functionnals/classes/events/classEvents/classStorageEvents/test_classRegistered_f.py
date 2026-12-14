"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStorageEvents.classRegistered import *

class Test_classRegistered_f(unittest.TestCase):
    """
        functional testing class of the ClassRegistered

            test scenarios:
                1. ClassRegistered lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassRegistered, ClassStorageEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 4101,
            "storageName": "node_registry",
            "storageAction": "register",
            "targetId": 42,
            "targetClassUuid": "registered-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 42001,
            "eventType": "classStorageEvent",
            "event": "Sensor node registered in node_registry",
            "subEvent": "registrationSuccess",
            "eventCode": 201,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassRegistered",
            "description": "Class registration notification event",
            "extraData": {"slot": 4},
            "classId": 65,
            "classLevel": 1,
            "classCode": 0x336,
            "className": "ClassRegistered",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class registered event class",
            "tags": ["class", "registered", "storage"],
            "sourceName": "registry_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_registered_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassRegistered(**self.baseData)
            assert evt.isConform == True
            assert evt.storageName == "node_registry"
            assert evt.storageAction == "register"

            targetInstance = MainClass(id=290, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetId == 290
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"storageName": "cluster_registry", "processed": True}) == True
            assert evt.storageName == "cluster_registry"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"storageName": "forged"}) == False
        with self.assertRaises(PermissionError):
            evt.storageName = "forged"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassRegistered(**self.baseData)

        try:
            raise evt
        except ClassRegistered as caughtEvent:
            assert caughtEvent.id == 4101
            assert caughtEvent.storageAction == "register"
            assert "storageAction: register" in str(caughtEvent)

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
        sourceEvt = ClassRegistered(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassRegistered.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassRegistered.__init_from_json__(exportedJson)
        fromBytesEvt = ClassRegistered.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassRegistered)
            assert isinstance(reconstructed, ClassStorageEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.storageName == sourceEvt.storageName
            assert reconstructed.storageAction == "register"

        targetEvt = ClassRegistered(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassRegistered(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassRegistered(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["storageName"] = "rogue_registry"
        tamperedEvt = ClassRegistered(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassRegistered(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.storageName = "backup_registry"
            differences = original.diff(cloneEvt)
            assert differences["storageName"] == {"old": "node_registry", "new": "backup_registry"}