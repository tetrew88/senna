"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classDeleted import *

class Test_classDeleted_f(unittest.TestCase):
    """
        functional testing class of the ClassDeleted

            test scenarios:
                1. ClassDeleted lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassDeleted, ClassLifeCycleEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 801,
            "targetId": 42,
            "targetClassUuid": "deleted-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 9001,
            "eventType": "classLifeCycleEvent",
            "event": "Sensor node instance deleted",
            "subEvent": "nodeDestroyed",
            "eventCode": 200,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "ClassDeleted",
            "description": "Class deletion notification event",
            "extraData": {"reason": "ttl_expired"},
            "classId": 32,
            "classLevel": 1,
            "classCode": 0x303,
            "className": "ClassDeleted",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class deleted event class",
            "tags": ["class", "deleted", "lifecycle"],
            "sourceName": "garbage_collector",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_class_deleted_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassDeleted(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 801
            assert evt.targetId == 42

            deletedInstance = MainClass(id=110, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            assert evt.set_target_from_instance(deletedInstance) == True
            assert evt.targetId == 110
            assert evt.targetClassUuid == deletedInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"targetId": 111, "processed": True}) == True
            assert evt.targetId == 111
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(deletedInstance) == False
        assert evt.update({"targetId": 999}) == False
        with self.assertRaises(PermissionError):
            evt.targetId = 999

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassDeleted(**self.baseData)

        try:
            raise evt
        except ClassDeleted as caughtEvent:
            assert caughtEvent.id == 801
            assert caughtEvent.targetId == 42
            assert "targetId: 42" in str(caughtEvent)

        with self.assertRaises(ClassLifeCycleEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ClassDeleted(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassDeleted.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassDeleted.__init_from_json__(exportedJson)
        fromBytesEvt = ClassDeleted.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassDeleted)
            assert isinstance(reconstructed, ClassLifeCycleEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceEvt.id
            assert reconstructed.targetId == sourceEvt.targetId

        targetEvt = ClassDeleted(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassDeleted(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassDeleted(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetId"] = 999
        tamperedEvt = ClassDeleted(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassDeleted(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.targetId = 88
            differences = original.diff(cloneEvt)
            assert differences["targetId"] == {"old": 42, "new": 88}