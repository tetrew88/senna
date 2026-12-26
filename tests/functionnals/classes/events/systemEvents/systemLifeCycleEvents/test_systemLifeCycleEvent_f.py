"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemLifeCycleEvent import *

class Test_systemLifeCycleEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemLifeCycleEvent

            attribute:
                systemLifeCycleEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemLifeCycleEvent(self, readOnly: bool = False):
        return SystemLifeCycleEvent(
            id=1,
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemLifeCycleEvent",
            event="system life cycle event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemLifeCycleEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemLifeCycleEvent",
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
            self.systemLifeCycleEvent = self.build_systemLifeCycleEvent()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemLifeCycleEvent.set_target_from_instance(source) == True
        assert self.systemLifeCycleEvent.targetId == 55
        assert self.systemLifeCycleEvent.targetClassUuid == source.uuid
        assert self.systemLifeCycleEvent.targetSystemName == source.systemName
        assert self.systemLifeCycleEvent.targetSystemMachine == source.systemMachine
        assert self.systemLifeCycleEvent.targetSystemComponentCount == 1

        assert self.systemLifeCycleEvent.treat() == True
        assert self.systemLifeCycleEvent.processed == True
        assert self.systemLifeCycleEvent.untreat() == True
        assert self.systemLifeCycleEvent.processed == False

        assert self.systemLifeCycleEvent.lock() == True
        assert self.systemLifeCycleEvent.set_target_from_instance(source) == False
        assert self.systemLifeCycleEvent.update({"targetId": 1}) == False
        assert self.systemLifeCycleEvent.unlock() == True
        assert self.systemLifeCycleEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemLifeCycleEvent
        except SystemLifeCycleEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemEvent):
            raise self.systemLifeCycleEvent
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemLifeCycleEvent
        with self.assertRaises(ClassEvent):
            raise self.systemLifeCycleEvent
        with self.assertRaises(Event):
            raise self.systemLifeCycleEvent
        with self.assertRaises(Exception):
            raise self.systemLifeCycleEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemLifeCycleEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemLifeCycleEvent.__init_from_bytes__(received.to_bytes())
                received = SystemLifeCycleEvent.__init_from_json__(received.to_json())

        assert received == self.systemLifeCycleEvent
        assert received.checksum == self.systemLifeCycleEvent.checksum
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemLifeCycleEvent(readOnly=False)
        assert target.from_bytes(self.systemLifeCycleEvent.to_bytes()) == True
        assert target == self.systemLifeCycleEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemLifeCycleEvent.to_dict()

        for key, alteredValue in [
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemLifeCycleEvent = SystemLifeCycleEvent(readOnly=False)
            assert alteredSystemLifeCycleEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemLifeCycleEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemLifeCycleEvent.clone(readOnly=False)
        assert clone != self.systemLifeCycleEvent

        clone._uuid = self.systemLifeCycleEvent.uuid
        clone._instantiationDatetime = self.systemLifeCycleEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemLifeCycleEvent.lastModificationDatetime
        assert clone == self.systemLifeCycleEvent
        assert self.systemLifeCycleEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemLifeCycleEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemLifeCycleEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemLifeCycleEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemLifeCycleEvent.to_dict()) == True
        assert target.checksum == self.systemLifeCycleEvent.checksum
