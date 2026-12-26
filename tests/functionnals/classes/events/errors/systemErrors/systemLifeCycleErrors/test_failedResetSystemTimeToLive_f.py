"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedResetSystemTimeToLive import *

class Test_failedResetSystemTimeToLive_f(unittest.TestCase):
    """
        functional testing class of the FailedResetSystemTimeToLive

            attribute:
                failedResetSystemTimeToLive: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedResetSystemTimeToLive(self, readOnly: bool = False):
        return FailedResetSystemTimeToLive(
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
            eventType="failedResetSystemTimeToLive",
            event="failed reset system time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedResetSystemTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedResetSystemTimeToLive",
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
            self.failedResetSystemTimeToLive = self.build_failedResetSystemTimeToLive()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedResetSystemTimeToLive.set_target_from_instance(source) == True
        assert self.failedResetSystemTimeToLive.targetId == 55
        assert self.failedResetSystemTimeToLive.targetClassUuid == source.uuid
        assert self.failedResetSystemTimeToLive.targetSystemName == source.systemName
        assert self.failedResetSystemTimeToLive.targetSystemMachine == source.systemMachine
        assert self.failedResetSystemTimeToLive.targetSystemComponentCount == 1

        assert self.failedResetSystemTimeToLive.treat() == True
        assert self.failedResetSystemTimeToLive.processed == True
        assert self.failedResetSystemTimeToLive.untreat() == True
        assert self.failedResetSystemTimeToLive.processed == False

        assert self.failedResetSystemTimeToLive.lock() == True
        assert self.failedResetSystemTimeToLive.set_target_from_instance(source) == False
        assert self.failedResetSystemTimeToLive.update({"targetId": 1}) == False
        assert self.failedResetSystemTimeToLive.unlock() == True
        assert self.failedResetSystemTimeToLive.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedResetSystemTimeToLive
        except FailedResetSystemTimeToLive as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemLifeCycleError):
            raise self.failedResetSystemTimeToLive
        with self.assertRaises(SystemError):
            raise self.failedResetSystemTimeToLive
        with self.assertRaises(SystemEvent):
            raise self.failedResetSystemTimeToLive
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedResetSystemTimeToLive
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedResetSystemTimeToLive
        with self.assertRaises(ClassError):
            raise self.failedResetSystemTimeToLive
        with self.assertRaises(ClassEvent):
            raise self.failedResetSystemTimeToLive
        with self.assertRaises(Error):
            raise self.failedResetSystemTimeToLive
        with self.assertRaises(Event):
            raise self.failedResetSystemTimeToLive
        with self.assertRaises(Exception):
            raise self.failedResetSystemTimeToLive

    def test_scenario_serialization_pipeline(self):
        received = self.failedResetSystemTimeToLive

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedResetSystemTimeToLive.__init_from_bytes__(received.to_bytes())
                received = FailedResetSystemTimeToLive.__init_from_json__(received.to_json())

        assert received == self.failedResetSystemTimeToLive
        assert received.checksum == self.failedResetSystemTimeToLive.checksum
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedResetSystemTimeToLive(readOnly=False)
        assert target.from_bytes(self.failedResetSystemTimeToLive.to_bytes()) == True
        assert target == self.failedResetSystemTimeToLive

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedResetSystemTimeToLive.to_dict()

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
            alteredFailedResetSystemTimeToLive = FailedResetSystemTimeToLive(readOnly=False)
            assert alteredFailedResetSystemTimeToLive.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedResetSystemTimeToLive.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedResetSystemTimeToLive.clone(readOnly=False)
        assert clone != self.failedResetSystemTimeToLive

        clone._uuid = self.failedResetSystemTimeToLive.uuid
        clone._instantiationDatetime = self.failedResetSystemTimeToLive.instantiationDatetime
        clone._lastModificationDatetime = self.failedResetSystemTimeToLive.lastModificationDatetime
        assert clone == self.failedResetSystemTimeToLive
        assert self.failedResetSystemTimeToLive.diff(clone) == {}

        clone.targetId = 88
        assert self.failedResetSystemTimeToLive.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedResetSystemTimeToLive(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedResetSystemTimeToLive.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedResetSystemTimeToLive.to_dict()) == True
        assert target.checksum == self.failedResetSystemTimeToLive.checksum
