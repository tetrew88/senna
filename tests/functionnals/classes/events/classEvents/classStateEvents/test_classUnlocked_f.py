"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classUnlocked import *

class Test_classUnlocked_f(unittest.TestCase):
    def setUp(self):
        self.baseData = {
            "id": 1201,
            "stateName": "readOnly",
            "oldState": "True",
            "newState": "False",
            "targetId": 42,
            "targetClassUuid": "unlocked-target-uuid-1234",
            "targetClassName": "SensorNode",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 13001,
            "eventType": "classUnlocked",
            "event": "Sensor node instance unlocked",
            "subEvent": "nodeUnlocked",
            "eventCode": 200,
            "eventLevel": 1,
            "processed": False,
            "readOnly": False,
            "classType": "ClassUnlocked",
            "description": "Class unlock notification event",
            "extraData": {"previousReadOnly": True, "newReadOnly": False},
            "classId": 36,
            "classLevel": 1,
            "classCode": 0x307,
            "className": "ClassUnlocked",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Class unlocked event class",
            "tags": ["class", "unlocked", "lifecycle"],
            "sourceName": "security_manager",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_class_unlocked_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            evt = ClassUnlocked(**self.baseData)
            assert evt.isConform == True
            assert evt.stateName == "readOnly"
            assert evt.oldState == "True"
            assert evt.newState == "False"

            unlockedInstance = MainClass(id=122, readOnly=False, className="ThermostatDevice", classId=22, classCode=0x220)
            assert evt.set_target_from_instance(unlockedInstance) == True
            assert evt.targetId == 122

            assert evt.treat() == True
            assert evt.processed == True
            assert evt.untreat() == True

        assert evt.lock() == True
        assert evt.set_target_from_instance(unlockedInstance) == False
        with self.assertRaises(PermissionError):
            evt.newState = "True"
        assert evt.unlock() == True

    def test_scenario_exception_raising_and_catching(self):
        evt = ClassUnlocked(**self.baseData)
        with self.assertRaises(ClassUnlocked):
            raise evt
        with self.assertRaises(ClassStateChanged):
            raise evt
        with self.assertRaises(ClassStateEvent):
            raise evt

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_and_checksum(self):
        sourceEvt = ClassUnlocked(**self.baseData)
        exportedBytes = sourceEvt.to_bytes()

        rebuilt = ClassUnlocked.__init_from_bytes__(exportedBytes)
        assert isinstance(rebuilt, ClassUnlocked)
        assert isinstance(rebuilt, ClassStateChanged)
        assert isinstance(rebuilt, ClassStateEvent)
        assert rebuilt.isConform == True
        assert rebuilt.id == sourceEvt.id
        assert rebuilt.stateName == sourceEvt.stateName
        assert rebuilt.oldState == sourceEvt.oldState
        assert rebuilt.newState == sourceEvt.newState
        assert rebuilt.targetId == sourceEvt.targetId

        targetEvt = ClassUnlocked(readOnly=False)
        assert targetEvt.from_bytes(exportedBytes) == True
        assert targetEvt == sourceEvt

        tampered = sourceEvt.to_dict()
        tampered["newState"] = "True"
        tamperedEvt = ClassUnlocked(readOnly=False)
        assert tamperedEvt.from_dict(tampered) == True
        assert tamperedEvt.checksum != sourceEvt.checksum