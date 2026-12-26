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


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassUnlocked(
            stateName="readOnly_identity",
            oldState="True_identity",
            newState="False_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classStateEvent_identity",
            event="class unlocked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassUnlocked_identity",
            description="instance of class unlocked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassUnlocked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class unlocked event_identity",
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
                received = ClassUnlocked.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = ClassUnlocked.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = ClassUnlocked(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
