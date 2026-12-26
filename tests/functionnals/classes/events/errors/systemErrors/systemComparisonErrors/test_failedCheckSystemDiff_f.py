"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComparisonErrors.failedCheckSystemDiff import *

class Test_failedCheckSystemDiff_f(unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemDiff

            attribute:
                failedCheckSystemDiff: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCheckSystemDiff(self, readOnly: bool = False):
        return FailedCheckSystemDiff(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedCheckSystemDiff",
            event="failed check system diff",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemDiff",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemDiff",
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
            self.failedCheckSystemDiff = self.build_failedCheckSystemDiff()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCheckSystemDiff.set_target_from_instance(source) == True
        assert self.failedCheckSystemDiff.targetId == 55
        assert self.failedCheckSystemDiff.targetClassUuid == source.uuid
        assert self.failedCheckSystemDiff.targetSystemName == source.systemName
        assert self.failedCheckSystemDiff.targetSystemMachine == source.systemMachine
        assert self.failedCheckSystemDiff.targetSystemComponentCount == 1

        assert self.failedCheckSystemDiff.treat() == True
        assert self.failedCheckSystemDiff.processed == True
        assert self.failedCheckSystemDiff.untreat() == True
        assert self.failedCheckSystemDiff.processed == False

        assert self.failedCheckSystemDiff.lock() == True
        assert self.failedCheckSystemDiff.set_target_from_instance(source) == False
        assert self.failedCheckSystemDiff.update({"targetId": 1}) == False
        assert self.failedCheckSystemDiff.unlock() == True
        assert self.failedCheckSystemDiff.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCheckSystemDiff
        except FailedCheckSystemDiff as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComparisonError):
            raise self.failedCheckSystemDiff
        with self.assertRaises(SystemError):
            raise self.failedCheckSystemDiff
        with self.assertRaises(SystemEvent):
            raise self.failedCheckSystemDiff
        with self.assertRaises(ClassComparisonError):
            raise self.failedCheckSystemDiff
        with self.assertRaises(ClassComparisonEvent):
            raise self.failedCheckSystemDiff
        with self.assertRaises(ClassError):
            raise self.failedCheckSystemDiff
        with self.assertRaises(ClassEvent):
            raise self.failedCheckSystemDiff
        with self.assertRaises(Error):
            raise self.failedCheckSystemDiff
        with self.assertRaises(Event):
            raise self.failedCheckSystemDiff
        with self.assertRaises(Exception):
            raise self.failedCheckSystemDiff

    def test_scenario_serialization_pipeline(self):
        received = self.failedCheckSystemDiff

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCheckSystemDiff.__init_from_bytes__(received.to_bytes())
                received = FailedCheckSystemDiff.__init_from_json__(received.to_json())

        assert received == self.failedCheckSystemDiff
        assert received.checksum == self.failedCheckSystemDiff.checksum
        assert received.comparedId == 50
        assert received.comparedClassUuid == "test-compared-uuid"
        assert received.comparedClassName == "TestCompared"
        assert received.comparedClassId == 14
        assert received.comparedClassCode == 320
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedCheckSystemDiff(readOnly=False)
        assert target.from_bytes(self.failedCheckSystemDiff.to_bytes()) == True
        assert target == self.failedCheckSystemDiff

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCheckSystemDiff.to_dict()

        for key, alteredValue in [
            ("comparedId", 51),
            ("comparedClassUuid", "new-compared-uuid"),
            ("comparedClassName", "NewCompared"),
            ("comparedClassId", 15),
            ("comparedClassCode", 321),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredFailedCheckSystemDiff = FailedCheckSystemDiff(readOnly=False)
            assert alteredFailedCheckSystemDiff.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCheckSystemDiff.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCheckSystemDiff.clone(readOnly=False)
        assert clone != self.failedCheckSystemDiff

        clone._uuid = self.failedCheckSystemDiff.uuid
        clone._instantiationDatetime = self.failedCheckSystemDiff.instantiationDatetime
        clone._lastModificationDatetime = self.failedCheckSystemDiff.lastModificationDatetime
        assert clone == self.failedCheckSystemDiff
        assert self.failedCheckSystemDiff.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCheckSystemDiff.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCheckSystemDiff(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCheckSystemDiff.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCheckSystemDiff.to_dict()) == True
        assert target.checksum == self.failedCheckSystemDiff.checksum
