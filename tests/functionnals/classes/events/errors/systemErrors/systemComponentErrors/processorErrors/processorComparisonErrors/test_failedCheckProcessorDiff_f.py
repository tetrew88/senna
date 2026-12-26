"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorComparisonErrors.failedCheckProcessorDiff import *

class Test_failedCheckProcessorDiff_f(unittest.TestCase):
    """
        functional testing class of the FailedCheckProcessorDiff

            attribute:
                failedCheckProcessorDiff: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCheckProcessorDiff(self, readOnly: bool = False):
        return FailedCheckProcessorDiff(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
            targetProcessorCurrentFrequency=3600.0,
            targetProcessorUsagePercentage=12.5,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedCheckProcessorDiff",
            event="failed check processor diff",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckProcessorDiff",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckProcessorDiff",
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
            self.failedCheckProcessorDiff = self.build_failedCheckProcessorDiff()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCheckProcessorDiff.set_target_from_instance(source) == True
        assert self.failedCheckProcessorDiff.targetId == 55
        assert self.failedCheckProcessorDiff.targetClassUuid == source.uuid
        assert self.failedCheckProcessorDiff.targetComponentName == source.componentName
        assert self.failedCheckProcessorDiff.targetComponentType == source.componentType
        assert self.failedCheckProcessorDiff.targetSystemId == source.systemId
        assert self.failedCheckProcessorDiff.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedCheckProcessorDiff.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedCheckProcessorDiff.treat() == True
        assert self.failedCheckProcessorDiff.processed == True
        assert self.failedCheckProcessorDiff.untreat() == True
        assert self.failedCheckProcessorDiff.processed == False

        assert self.failedCheckProcessorDiff.lock() == True
        assert self.failedCheckProcessorDiff.set_target_from_instance(source) == False
        assert self.failedCheckProcessorDiff.update({"targetId": 1}) == False
        assert self.failedCheckProcessorDiff.unlock() == True
        assert self.failedCheckProcessorDiff.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCheckProcessorDiff
        except FailedCheckProcessorDiff as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorComparisonError):
            raise self.failedCheckProcessorDiff
        with self.assertRaises(ProcessorError):
            raise self.failedCheckProcessorDiff
        with self.assertRaises(ProcessorEvent):
            raise self.failedCheckProcessorDiff
        with self.assertRaises(FailedCheckSystemComponentDiff):
            raise self.failedCheckProcessorDiff
        with self.assertRaises(SystemComponentComparisonError):
            raise self.failedCheckProcessorDiff
        with self.assertRaises(SystemComponentError):
            raise self.failedCheckProcessorDiff
        with self.assertRaises(SystemComponentEvent):
            raise self.failedCheckProcessorDiff
        with self.assertRaises(ClassComparisonError):
            raise self.failedCheckProcessorDiff
        with self.assertRaises(ClassComparisonEvent):
            raise self.failedCheckProcessorDiff
        with self.assertRaises(ClassError):
            raise self.failedCheckProcessorDiff
        with self.assertRaises(ClassEvent):
            raise self.failedCheckProcessorDiff
        with self.assertRaises(Error):
            raise self.failedCheckProcessorDiff
        with self.assertRaises(Event):
            raise self.failedCheckProcessorDiff
        with self.assertRaises(Exception):
            raise self.failedCheckProcessorDiff

    def test_scenario_serialization_pipeline(self):
        received = self.failedCheckProcessorDiff

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCheckProcessorDiff.__init_from_bytes__(received.to_bytes())
                received = FailedCheckProcessorDiff.__init_from_json__(received.to_json())

        assert received == self.failedCheckProcessorDiff
        assert received.checksum == self.failedCheckProcessorDiff.checksum
        assert received.comparedId == 50
        assert received.comparedClassUuid == "test-compared-uuid"
        assert received.comparedClassName == "TestCompared"
        assert received.comparedClassId == 14
        assert received.comparedClassCode == 320
        assert received.targetProcessorCurrentFrequency == 3600.0
        assert received.targetProcessorUsagePercentage == 12.5
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedCheckProcessorDiff(readOnly=False)
        assert target.from_bytes(self.failedCheckProcessorDiff.to_bytes()) == True
        assert target == self.failedCheckProcessorDiff

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCheckProcessorDiff.to_dict()

        for key, alteredValue in [
            ("comparedId", 51),
            ("comparedClassUuid", "new-compared-uuid"),
            ("comparedClassName", "NewCompared"),
            ("comparedClassId", 15),
            ("comparedClassCode", 321),
            ("targetProcessorCurrentFrequency", 4200.5),
            ("targetProcessorUsagePercentage", 95.5),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredFailedCheckProcessorDiff = FailedCheckProcessorDiff(readOnly=False)
            assert alteredFailedCheckProcessorDiff.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCheckProcessorDiff.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCheckProcessorDiff.clone(readOnly=False)
        assert clone != self.failedCheckProcessorDiff

        clone._uuid = self.failedCheckProcessorDiff.uuid
        clone._instantiationDatetime = self.failedCheckProcessorDiff.instantiationDatetime
        clone._lastModificationDatetime = self.failedCheckProcessorDiff.lastModificationDatetime
        assert clone == self.failedCheckProcessorDiff
        assert self.failedCheckProcessorDiff.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCheckProcessorDiff.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCheckProcessorDiff(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCheckProcessorDiff.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCheckProcessorDiff.to_dict()) == True
        assert target.checksum == self.failedCheckProcessorDiff.checksum
