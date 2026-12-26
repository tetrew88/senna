"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemTimeToLiveUpdated import *

class Test_systemTimeToLiveUpdated_f(unittest.TestCase):
    """
        functional testing class of the SystemTimeToLiveUpdated

            attribute:
                systemTimeToLiveUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemTimeToLiveUpdated(self, readOnly: bool = False):
        return SystemTimeToLiveUpdated(
            id=1,
            oldTimeToLive=10,
            newTimeToLive=30,
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemTimeToLiveUpdated",
            event="system time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemTimeToLiveUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemTimeToLiveUpdated",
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
            self.systemTimeToLiveUpdated = self.build_systemTimeToLiveUpdated()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemTimeToLiveUpdated.set_target_from_instance(source) == True
        assert self.systemTimeToLiveUpdated.targetId == 55
        assert self.systemTimeToLiveUpdated.targetClassUuid == source.uuid
        assert self.systemTimeToLiveUpdated.targetSystemName == source.systemName
        assert self.systemTimeToLiveUpdated.targetSystemMachine == source.systemMachine
        assert self.systemTimeToLiveUpdated.targetSystemComponentCount == 1

        assert self.systemTimeToLiveUpdated.treat() == True
        assert self.systemTimeToLiveUpdated.processed == True
        assert self.systemTimeToLiveUpdated.untreat() == True
        assert self.systemTimeToLiveUpdated.processed == False

        assert self.systemTimeToLiveUpdated.lock() == True
        assert self.systemTimeToLiveUpdated.set_target_from_instance(source) == False
        assert self.systemTimeToLiveUpdated.update({"targetId": 1}) == False
        assert self.systemTimeToLiveUpdated.unlock() == True
        assert self.systemTimeToLiveUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemTimeToLiveUpdated
        except SystemTimeToLiveUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemLifeCycleEvent):
            raise self.systemTimeToLiveUpdated
        with self.assertRaises(SystemEvent):
            raise self.systemTimeToLiveUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemTimeToLiveUpdated
        with self.assertRaises(ClassEvent):
            raise self.systemTimeToLiveUpdated
        with self.assertRaises(Event):
            raise self.systemTimeToLiveUpdated
        with self.assertRaises(Exception):
            raise self.systemTimeToLiveUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.systemTimeToLiveUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemTimeToLiveUpdated.__init_from_bytes__(received.to_bytes())
                received = SystemTimeToLiveUpdated.__init_from_json__(received.to_json())

        assert received == self.systemTimeToLiveUpdated
        assert received.checksum == self.systemTimeToLiveUpdated.checksum
        assert received.oldTimeToLive == 10
        assert received.newTimeToLive == 30
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemTimeToLiveUpdated(readOnly=False)
        assert target.from_bytes(self.systemTimeToLiveUpdated.to_bytes()) == True
        assert target == self.systemTimeToLiveUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemTimeToLiveUpdated.to_dict()

        for key, alteredValue in [
            ("oldTimeToLive", 20),
            ("newTimeToLive", 40),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemTimeToLiveUpdated = SystemTimeToLiveUpdated(readOnly=False)
            assert alteredSystemTimeToLiveUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemTimeToLiveUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemTimeToLiveUpdated.clone(readOnly=False)
        assert clone != self.systemTimeToLiveUpdated

        clone._uuid = self.systemTimeToLiveUpdated.uuid
        clone._instantiationDatetime = self.systemTimeToLiveUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.systemTimeToLiveUpdated.lastModificationDatetime
        assert clone == self.systemTimeToLiveUpdated
        assert self.systemTimeToLiveUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemTimeToLiveUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemTimeToLiveUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemTimeToLiveUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemTimeToLiveUpdated.to_dict()) == True
        assert target.checksum == self.systemTimeToLiveUpdated.checksum
