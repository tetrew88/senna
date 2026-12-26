"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemTimeToLiveResetted import *

class Test_systemTimeToLiveResetted_f(unittest.TestCase):
    """
        functional testing class of the SystemTimeToLiveResetted

            attribute:
                systemTimeToLiveResetted: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemTimeToLiveResetted(self, readOnly: bool = False):
        return SystemTimeToLiveResetted(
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
            eventType="systemTimeToLiveResetted",
            event="system time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemTimeToLiveResetted",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemTimeToLiveResetted",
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
            self.systemTimeToLiveResetted = self.build_systemTimeToLiveResetted()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemTimeToLiveResetted.set_target_from_instance(source) == True
        assert self.systemTimeToLiveResetted.targetId == 55
        assert self.systemTimeToLiveResetted.targetClassUuid == source.uuid
        assert self.systemTimeToLiveResetted.targetSystemName == source.systemName
        assert self.systemTimeToLiveResetted.targetSystemMachine == source.systemMachine
        assert self.systemTimeToLiveResetted.targetSystemComponentCount == 1

        assert self.systemTimeToLiveResetted.treat() == True
        assert self.systemTimeToLiveResetted.processed == True
        assert self.systemTimeToLiveResetted.untreat() == True
        assert self.systemTimeToLiveResetted.processed == False

        assert self.systemTimeToLiveResetted.lock() == True
        assert self.systemTimeToLiveResetted.set_target_from_instance(source) == False
        assert self.systemTimeToLiveResetted.update({"targetId": 1}) == False
        assert self.systemTimeToLiveResetted.unlock() == True
        assert self.systemTimeToLiveResetted.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemTimeToLiveResetted
        except SystemTimeToLiveResetted as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemTimeToLiveUpdated):
            raise self.systemTimeToLiveResetted
        with self.assertRaises(SystemLifeCycleEvent):
            raise self.systemTimeToLiveResetted
        with self.assertRaises(SystemEvent):
            raise self.systemTimeToLiveResetted
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemTimeToLiveResetted
        with self.assertRaises(ClassEvent):
            raise self.systemTimeToLiveResetted
        with self.assertRaises(Event):
            raise self.systemTimeToLiveResetted
        with self.assertRaises(Exception):
            raise self.systemTimeToLiveResetted

    def test_scenario_serialization_pipeline(self):
        received = self.systemTimeToLiveResetted

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemTimeToLiveResetted.__init_from_bytes__(received.to_bytes())
                received = SystemTimeToLiveResetted.__init_from_json__(received.to_json())

        assert received == self.systemTimeToLiveResetted
        assert received.checksum == self.systemTimeToLiveResetted.checksum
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

        target = SystemTimeToLiveResetted(readOnly=False)
        assert target.from_bytes(self.systemTimeToLiveResetted.to_bytes()) == True
        assert target == self.systemTimeToLiveResetted

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemTimeToLiveResetted.to_dict()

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
            alteredSystemTimeToLiveResetted = SystemTimeToLiveResetted(readOnly=False)
            assert alteredSystemTimeToLiveResetted.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemTimeToLiveResetted.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemTimeToLiveResetted.clone(readOnly=False)
        assert clone != self.systemTimeToLiveResetted

        clone._uuid = self.systemTimeToLiveResetted.uuid
        clone._instantiationDatetime = self.systemTimeToLiveResetted.instantiationDatetime
        clone._lastModificationDatetime = self.systemTimeToLiveResetted.lastModificationDatetime
        assert clone == self.systemTimeToLiveResetted
        assert self.systemTimeToLiveResetted.diff(clone) == {}

        clone.targetId = 88
        assert self.systemTimeToLiveResetted.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemTimeToLiveResetted(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemTimeToLiveResetted.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemTimeToLiveResetted.to_dict()) == True
        assert target.checksum == self.systemTimeToLiveResetted.checksum
