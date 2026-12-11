"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classLifeCycleEvent import *

class Test_classLifeCycleEvent_f(unittest.TestCase):
    """
        functional testing class of the ClassLifeCycleEvent

            test scenarios:
                1. ClassLifeCycleEvent lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassLifeCycleEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 2301,
            "targetId": 42,
            "targetClassUuid": "lifecycle-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 24001,
            "eventType": "classLifeCycleEvent",
            "event": "Sensor node life cycle event",
            "subEvent": "lifeCycleStep",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassLifeCycleEvent",
            "description": "Class life cycle base event",
            "extraData": {"phase": "runtime"},
            "classId": 47,
            "classLevel": 1,
            "classCode": 0x318,
            "className": "ClassLifeCycleEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class life cycle event class",
            "tags": ["class", "lifecycle", "core"],
            "sourceName": "lifecycle_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_lifecycle_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassLifeCycleEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.id == 2301
            assert evt.targetId == 42

            targetInstance = MainClass(id=170, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetId == 170
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"targetId": 171, "processed": True}) == True
            assert evt.targetId == 171
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"targetId": 999}) == False
        with self.assertRaises(PermissionError):
            evt.targetId = 999

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassLifeCycleEvent(**self.baseData)

        try:
            raise evt
        except ClassLifeCycleEvent as caughtEvent:
            assert caughtEvent.id == 2301
            assert caughtEvent.targetId == 42
            assert "targetId: 42" in str(caughtEvent)

        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ClassLifeCycleEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassLifeCycleEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassLifeCycleEvent.__init_from_json__(exportedJson)
        fromBytesEvt = ClassLifeCycleEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassLifeCycleEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceEvt.id
            assert reconstructed.targetId == sourceEvt.targetId

        targetEvt = ClassLifeCycleEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassLifeCycleEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassLifeCycleEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetId"] = 999
        tamperedEvt = ClassLifeCycleEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassLifeCycleEvent(**self.baseData)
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