"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStorageEvents.classUnregistered import *

class Test_classUnregistered_f(unittest.TestCase):
    """
        functional testing class of the ClassUnregistered

            test scenarios:
                1. ClassUnregistered lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassUnregistered, ClassStorageEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 4201,
            "storageName": "node_registry",
            "storageAction": "unregister",
            "targetId": 42,
            "targetClassUuid": "unregistered-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 43001,
            "eventType": "classStorageEvent",
            "event": "Sensor node unregistered from node_registry",
            "subEvent": "unregistrationSuccess",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassUnregistered",
            "description": "Class unregistration notification event",
            "extraData": {"reason": "shutdown"},
            "classId": 66,
            "classLevel": 1,
            "classCode": 0x337,
            "className": "ClassUnregistered",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class unregistered event class",
            "tags": ["class", "unregistered", "storage"],
            "sourceName": "registry_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_unregistered_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassUnregistered(**self.baseData)
            assert evt.isConform == True
            assert evt.storageName == "node_registry"
            assert evt.storageAction == "unregister"

            targetInstance = MainClass(id=300, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetId == 300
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
        evt = ClassUnregistered(**self.baseData)

        try:
            raise evt
        except ClassUnregistered as caughtEvent:
            assert caughtEvent.id == 4201
            assert caughtEvent.storageAction == "unregister"
            assert "storageAction: unregister" in str(caughtEvent)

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
        sourceEvt = ClassUnregistered(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassUnregistered.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassUnregistered.__init_from_json__(exportedJson)
        fromBytesEvt = ClassUnregistered.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassUnregistered)
            assert isinstance(reconstructed, ClassStorageEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.storageName == sourceEvt.storageName
            assert reconstructed.storageAction == "unregister"

        targetEvt = ClassUnregistered(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassUnregistered(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassUnregistered(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["storageName"] = "rogue_registry"
        tamperedEvt = ClassUnregistered(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassUnregistered(**self.baseData)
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
