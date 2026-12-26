"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComparisonErrors.failedCheckSystemEquality import *

class Test_failedCheckSystemEquality_f(unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemEquality

            attribute:
                failedCheckSystemEquality: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCheckSystemEquality(self, readOnly: bool = False):
        return FailedCheckSystemEquality(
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
            eventType="failedCheckSystemEquality",
            event="failed check system equality",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemEquality",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemEquality",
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
            self.failedCheckSystemEquality = self.build_failedCheckSystemEquality()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCheckSystemEquality.set_target_from_instance(source) == True
        assert self.failedCheckSystemEquality.targetId == 55
        assert self.failedCheckSystemEquality.targetClassUuid == source.uuid
        assert self.failedCheckSystemEquality.targetSystemName == source.systemName
        assert self.failedCheckSystemEquality.targetSystemMachine == source.systemMachine
        assert self.failedCheckSystemEquality.targetSystemComponentCount == 1

        assert self.failedCheckSystemEquality.treat() == True
        assert self.failedCheckSystemEquality.processed == True
        assert self.failedCheckSystemEquality.untreat() == True
        assert self.failedCheckSystemEquality.processed == False

        assert self.failedCheckSystemEquality.lock() == True
        assert self.failedCheckSystemEquality.set_target_from_instance(source) == False
        assert self.failedCheckSystemEquality.update({"targetId": 1}) == False
        assert self.failedCheckSystemEquality.unlock() == True
        assert self.failedCheckSystemEquality.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCheckSystemEquality
        except FailedCheckSystemEquality as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComparisonError):
            raise self.failedCheckSystemEquality
        with self.assertRaises(SystemError):
            raise self.failedCheckSystemEquality
        with self.assertRaises(SystemEvent):
            raise self.failedCheckSystemEquality
        with self.assertRaises(ClassComparisonError):
            raise self.failedCheckSystemEquality
        with self.assertRaises(ClassComparisonEvent):
            raise self.failedCheckSystemEquality
        with self.assertRaises(ClassError):
            raise self.failedCheckSystemEquality
        with self.assertRaises(ClassEvent):
            raise self.failedCheckSystemEquality
        with self.assertRaises(Error):
            raise self.failedCheckSystemEquality
        with self.assertRaises(Event):
            raise self.failedCheckSystemEquality
        with self.assertRaises(Exception):
            raise self.failedCheckSystemEquality

    def test_scenario_serialization_pipeline(self):
        received = self.failedCheckSystemEquality

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCheckSystemEquality.__init_from_bytes__(received.to_bytes())
                received = FailedCheckSystemEquality.__init_from_json__(received.to_json())

        assert received == self.failedCheckSystemEquality
        assert received.checksum == self.failedCheckSystemEquality.checksum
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

        target = FailedCheckSystemEquality(readOnly=False)
        assert target.from_bytes(self.failedCheckSystemEquality.to_bytes()) == True
        assert target == self.failedCheckSystemEquality

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCheckSystemEquality.to_dict()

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
            alteredFailedCheckSystemEquality = FailedCheckSystemEquality(readOnly=False)
            assert alteredFailedCheckSystemEquality.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCheckSystemEquality.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCheckSystemEquality.clone(readOnly=False)
        assert clone != self.failedCheckSystemEquality

        clone._uuid = self.failedCheckSystemEquality.uuid
        clone._instantiationDatetime = self.failedCheckSystemEquality.instantiationDatetime
        clone._lastModificationDatetime = self.failedCheckSystemEquality.lastModificationDatetime
        assert clone == self.failedCheckSystemEquality
        assert self.failedCheckSystemEquality.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCheckSystemEquality.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCheckSystemEquality(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCheckSystemEquality.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCheckSystemEquality.to_dict()) == True
        assert target.checksum == self.failedCheckSystemEquality.checksum
