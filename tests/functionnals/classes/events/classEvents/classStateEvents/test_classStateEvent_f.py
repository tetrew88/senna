"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classStateEvent import *

class Test_classStateEvent_f(unittest.TestCase):
    """
        functional testing class of the ClassStateEvent

            test scenarios:
                1. ClassStateEvent lifecycle & target binding via set_target_from_instance()
                2. Exception raising & hierarchical catching behavior (ClassStateEvent, ClassEvent, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 2201,
            "stateName": "isActive",
            "oldState": "False",
            "newState": "True",
            "targetId": 42,
            "targetClassUuid": "state-event-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 23001,
            "eventType": "classStateEvent",
            "event": "Sensor node state transition",
            "subEvent": "activeStateTransition",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassStateEvent",
            "description": "Class state base event",
            "extraData": {"trigger": "heartbeat_restored"},
            "classId": 46,
            "classLevel": 1,
            "classCode": 0x317,
            "className": "ClassStateEvent",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class state event class",
            "tags": ["class", "state", "transition"],
            "sourceName": "state_monitor",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_state_event_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassStateEvent(**self.baseData)
            assert evt.isConform == True
            assert evt.stateName == "isActive"
            assert evt.oldState == "False"
            assert evt.newState == "True"
            assert evt.targetId == 42

            targetInstance = MainClass(id=165, className="ThermostatDevice", classId=22, classCode=0x220)
            assert evt.set_target_from_instance(targetInstance) == True
            assert evt.targetId == 165
            assert evt.targetClassUuid == targetInstance.uuid

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert evt.update({"stateName": "classLevel", "oldState": "1", "newState": "3", "processed": True}) == True
            assert evt.stateName == "classLevel"
            assert evt.newState == "3"
            assert evt.processed == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(targetInstance) == False
        assert evt.update({"newState": "0"}) == False
        with self.assertRaises(PermissionError):
            evt.newState = "0"

        assert evt.unlock() == True
        assert evt.untreat() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassStateEvent(**self.baseData)

        try:
            raise evt
        except ClassStateEvent as caughtEvent:
            assert caughtEvent.id == 2201
            assert caughtEvent.stateName == "isActive"
            assert "stateName: isActive" in str(caughtEvent)

        with self.assertRaises(ClassEvent):
            raise evt
        with self.assertRaises(Event):
            raise evt
        with self.assertRaises(Exception):
            raise evt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceEvt = ClassStateEvent(**self.baseData)

        exportedDict = sourceEvt.to_dict()
        exportedJson = sourceEvt.to_json()
        exportedBytes = sourceEvt.to_bytes()

        fromDictEvt = ClassStateEvent.__init_from_dict__(exportedDict)
        fromJsonEvt = ClassStateEvent.__init_from_json__(exportedJson)
        fromBytesEvt = ClassStateEvent.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictEvt, fromJsonEvt, fromBytesEvt):
            assert isinstance(reconstructed, ClassStateEvent)
            assert isinstance(reconstructed, ClassEvent)
            assert reconstructed.isConform == True
            assert reconstructed.stateName == sourceEvt.stateName
            assert reconstructed.oldState == sourceEvt.oldState
            assert reconstructed.newState == sourceEvt.newState

        targetEvt = ClassStateEvent(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        evt = ClassStateEvent(**self.baseData)
        transmittedDict = evt.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedEvt = ClassStateEvent(readOnly=False)
        assert receivedEvt.from_dict(transmittedDict) == True
        assert receivedEvt.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["newState"] = "False"
        tamperedEvt = ClassStateEvent(readOnly=False)
        assert tamperedEvt.from_dict(tamperedDict) == True
        assert tamperedEvt.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = ClassStateEvent(**self.baseData)
            cloneEvt = original.clone(readOnly=False)

            assert cloneEvt.uuid != original.uuid
            assert cloneEvt != original

            cloneEvt._uuid = original.uuid
            cloneEvt._instantiationDatetime = original.instantiationDatetime
            cloneEvt._lastModificationDatetime = original.lastModificationDatetime
            assert cloneEvt == original
            assert original.diff(cloneEvt) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneEvt.newState = "False"
            differences = original.diff(cloneEvt)
            assert differences["newState"] == {"old": "True", "new": "False"}