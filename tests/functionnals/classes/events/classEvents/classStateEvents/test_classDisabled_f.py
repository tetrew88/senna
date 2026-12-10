"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classDisabled import *

class Test_classDisabled_f(unittest.TestCase):
    def setUp(self):
        self.baseData = {
            "id": 1001,
            "stateName": "isActive",
            "oldState": "True",
            "newState": "False",
            "targetId": 42,
            "targetClassUuid": "disabled-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 11001,
            "eventType": "classDisabled",
            "event": "Sensor node instance disabled",
            "subEvent": "nodeDisabled",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassDisabled",
            "description": "Class deactivation notification event",
            "extraData": {"previousState": True, "newState": False},
            "classId": 34,
            "classLevel": 1,
            "classCode": 0x305,
            "className": "ClassDisabled",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class disabled event class",
            "tags": ["class", "disabled", "lifecycle"],
            "sourceName": "state_manager",
            "timeToLive": 300,
            "priority": 1
        }

    def test_scenario_class_disabled_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassDisabled(**self.baseData)
            assert evt.isConform == True
            assert evt.stateName == "isActive"
            assert evt.oldState == "True"
            assert evt.newState == "False"

            disabledInstance = MainClass(id=118, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            assert evt.set_target_from_instance(disabledInstance) == True
            assert evt.targetId == 118

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True
            assert evt.processed == False

        assert evt.lock() == True
        assert evt.set_target_from_instance(disabledInstance) == False
        with self.assertRaises(PermissionError):
            evt.newState = "True"
        assert evt.unlock() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassDisabled(**self.baseData)
        with self.assertRaises(ClassDisabled):
            raise evt
        with self.assertRaises(ClassStateChanged):
            raise evt
        with self.assertRaises(ClassStateEvent):
            raise evt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_and_checksum(self):
        sourceEvt = ClassDisabled(**self.baseData)
        exportedBytes = sourceEvt.to_bytes()

        rebuilt = ClassDisabled.__init_from_bytes__(exportedBytes)
        assert isinstance(rebuilt, ClassDisabled)
        assert isinstance(rebuilt, ClassStateChanged)
        assert isinstance(rebuilt, ClassStateEvent)
        assert rebuilt.isConform == True
        assert rebuilt.id == sourceEvt.id
        assert rebuilt.stateName == sourceEvt.stateName
        assert rebuilt.oldState == sourceEvt.oldState
        assert rebuilt.newState == sourceEvt.newState
        assert rebuilt.targetId == sourceEvt.targetId

        targetEvt = ClassDisabled(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

        tampered = sourceEvt.to_dict()
        tampered["newState"] = "True"
        tamperedEvt = ClassDisabled(readOnly=False)
        assert tamperedEvt.from_dict(tampered) == True
        assert tamperedEvt.checksum != sourceEvt.checksum