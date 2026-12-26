"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedUpdateSystemTimeToLive import *

class Test_failedUpdateSystemTimeToLive_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemTimeToLive

            attribute:
                failedUpdateSystemTimeToLive: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateSystemTimeToLive(self, readOnly: bool = False):
        return FailedUpdateSystemTimeToLive(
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
            eventType="failedUpdateSystemTimeToLive",
            event="failed update system time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemTimeToLive",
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
            self.failedUpdateSystemTimeToLive = self.build_failedUpdateSystemTimeToLive()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateSystemTimeToLive.set_target_from_instance(source) == True
        assert self.failedUpdateSystemTimeToLive.targetId == 55
        assert self.failedUpdateSystemTimeToLive.targetClassUuid == source.uuid
        assert self.failedUpdateSystemTimeToLive.targetSystemName == source.systemName
        assert self.failedUpdateSystemTimeToLive.targetSystemMachine == source.systemMachine
        assert self.failedUpdateSystemTimeToLive.targetSystemComponentCount == 1

        assert self.failedUpdateSystemTimeToLive.treat() == True
        assert self.failedUpdateSystemTimeToLive.processed == True
        assert self.failedUpdateSystemTimeToLive.untreat() == True
        assert self.failedUpdateSystemTimeToLive.processed == False

        assert self.failedUpdateSystemTimeToLive.lock() == True
        assert self.failedUpdateSystemTimeToLive.set_target_from_instance(source) == False
        assert self.failedUpdateSystemTimeToLive.update({"targetId": 1}) == False
        assert self.failedUpdateSystemTimeToLive.unlock() == True
        assert self.failedUpdateSystemTimeToLive.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateSystemTimeToLive
        except FailedUpdateSystemTimeToLive as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemLifeCycleError):
            raise self.failedUpdateSystemTimeToLive
        with self.assertRaises(SystemError):
            raise self.failedUpdateSystemTimeToLive
        with self.assertRaises(SystemEvent):
            raise self.failedUpdateSystemTimeToLive
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedUpdateSystemTimeToLive
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedUpdateSystemTimeToLive
        with self.assertRaises(ClassError):
            raise self.failedUpdateSystemTimeToLive
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateSystemTimeToLive
        with self.assertRaises(Error):
            raise self.failedUpdateSystemTimeToLive
        with self.assertRaises(Event):
            raise self.failedUpdateSystemTimeToLive
        with self.assertRaises(Exception):
            raise self.failedUpdateSystemTimeToLive

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateSystemTimeToLive

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateSystemTimeToLive.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateSystemTimeToLive.__init_from_json__(received.to_json())

        assert received == self.failedUpdateSystemTimeToLive
        assert received.checksum == self.failedUpdateSystemTimeToLive.checksum
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedUpdateSystemTimeToLive(readOnly=False)
        assert target.from_bytes(self.failedUpdateSystemTimeToLive.to_bytes()) == True
        assert target == self.failedUpdateSystemTimeToLive

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateSystemTimeToLive.to_dict()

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
            alteredFailedUpdateSystemTimeToLive = FailedUpdateSystemTimeToLive(readOnly=False)
            assert alteredFailedUpdateSystemTimeToLive.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateSystemTimeToLive.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateSystemTimeToLive.clone(readOnly=False)
        assert clone != self.failedUpdateSystemTimeToLive

        clone._uuid = self.failedUpdateSystemTimeToLive.uuid
        clone._instantiationDatetime = self.failedUpdateSystemTimeToLive.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateSystemTimeToLive.lastModificationDatetime
        assert clone == self.failedUpdateSystemTimeToLive
        assert self.failedUpdateSystemTimeToLive.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateSystemTimeToLive.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateSystemTimeToLive(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateSystemTimeToLive.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateSystemTimeToLive.to_dict()) == True
        assert target.checksum == self.failedUpdateSystemTimeToLive.checksum
