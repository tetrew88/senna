"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemStateEvent import *

class Test_systemStateEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemStateEvent

            attribute:
                systemStateEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStateEvent(self, readOnly: bool = False):
        return SystemStateEvent(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemStateEvent",
            event="system state event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStateEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStateEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["testTag", "nested"],
            sourceName="testSource",
            timeToLive=0,
            priority=2
        )

    def setUp(self):
        with freeze_time("2026-01-01 10:00:00"):
            self.systemStateEvent = self.build_systemStateEvent()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStateEvent.set_target_from_instance(source) == True
        assert self.systemStateEvent.targetId == 55
        assert self.systemStateEvent.targetClassUuid == source.uuid
        assert self.systemStateEvent.targetSystemName == source.systemName
        assert self.systemStateEvent.targetSystemMachine == source.systemMachine
        assert self.systemStateEvent.targetSystemComponentCount == 1

        assert self.systemStateEvent.treat() == True
        assert self.systemStateEvent.processed == True
        assert self.systemStateEvent.untreat() == True
        assert self.systemStateEvent.processed == False

        assert self.systemStateEvent.lock() == True
        assert self.systemStateEvent.set_target_from_instance(source) == False
        assert self.systemStateEvent.update({"targetId": 1}) == False
        assert self.systemStateEvent.unlock() == True
        assert self.systemStateEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStateEvent
        except SystemStateEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemEvent):
            raise self.systemStateEvent
        with self.assertRaises(ClassStateEvent):
            raise self.systemStateEvent
        with self.assertRaises(ClassEvent):
            raise self.systemStateEvent
        with self.assertRaises(Event):
            raise self.systemStateEvent
        with self.assertRaises(Exception):
            raise self.systemStateEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemStateEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStateEvent.__init_from_bytes__(received.to_bytes())
                received = SystemStateEvent.__init_from_json__(received.to_json())

        assert received == self.systemStateEvent
        assert received.checksum == self.systemStateEvent.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemStateEvent(readOnly=False)
        assert target.from_bytes(self.systemStateEvent.to_bytes()) == True
        assert target == self.systemStateEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStateEvent.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemStateEvent = SystemStateEvent(readOnly=False)
            assert alteredSystemStateEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStateEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStateEvent.clone(readOnly=False)
        assert clone != self.systemStateEvent

        clone._uuid = self.systemStateEvent.uuid
        clone._instantiationDatetime = self.systemStateEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemStateEvent.lastModificationDatetime
        assert clone == self.systemStateEvent
        assert self.systemStateEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStateEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStateEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStateEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStateEvent.to_dict()) == True
        assert target.checksum == self.systemStateEvent.checksum
