"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classPriorityChanged import *

class Test_classPriorityChanged_f(unittest.TestCase):
    """
        functional testing class of the ClassPriorityChanged

            test scenarios:
                1. ClassPriorityChanged lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassPriorityChanged, ClassStateChanged, ClassStateEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 3001,
            "stateName": "priority",
            "oldState": "0",
            "newState": "3",
            "targetId": 42,
            "targetClassUuid": "priority-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 31001,
            "eventType": "classStateEvent",
            "event": "Sensor node priority escalated",
            "subEvent": "priorityEscalated",
            "eventCode": 200,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "ClassPriorityChanged",
            "description": "Class priority change notification event",
            "extraData": {"reason": "critical_alert"},
            "classId": 54,
            "classLevel": 1,
            "classCode": 0x325,
            "className": "ClassPriorityChanged",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class priority changed event class",
            "tags": ["class", "priority", "state"],
            "sourceName": "priority_scheduler",
            "timeToLive": 300,
            "priority": 3
        }

    def test_scenario_class_priority_changed_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassPriorityChanged(**self.baseData)
            assert evt.isConform == True
            assert evt.stateName == "priority"
            assert evt.oldState == "0"
            assert evt.newState == "3"

            targetInstance = MainClass(id=210, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220, priority=1)
            oldPriority = str(targetInstance.priority)
            targetInstance.priority = 3
            newPriority = str(targetInstance.priority)

            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.update({"oldState": oldPriority, "newState": newPriority}) == True
            assert evt.targetId == 210
            assert evt.oldState == "1"
            assert evt.newState == "3"

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"newState": "0"}) == False
        with self.assertRaises(PermissionError):
            evt.newState = "0"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassPriorityChanged(**self.baseData)

        try:
            raise evt
        except ClassPriorityChanged as caughtEvent:
            assert caughtEvent.id == 3001
            assert caughtEvent.stateName == "priority"
            assert "stateName: priority" in str(caughtEvent)

        with self.assertRaises(ClassStateChanged):
            raise evt
        with self.assertRaises(ClassStateEvent):
            raise evt
        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt

        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ClassPriorityChanged(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassPriorityChanged.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassPriorityChanged.__init_from_json__(exportedJson)
        fromBytesEvt = ClassPriorityChanged.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassPriorityChanged)
            assert isinstance(reconstructed, ClassStateChanged)
            assert isinstance(reconstructed, ClassStateEvent)
            assert reconstructed.isConform == True
            assert reconstructed.stateName == "priority"
            assert reconstructed.oldState == "0"
            assert reconstructed.newState == "3"

        targetEvt = ClassPriorityChanged(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassPriorityChanged(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassPriorityChanged(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["newState"] = "0"
        tamperedEvt = ClassPriorityChanged(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassPriorityChanged(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.newState = "2"
            differences = original.diff(cloneEvt)
            assert differences["newState"] == {"old": "3", "new": "2"}