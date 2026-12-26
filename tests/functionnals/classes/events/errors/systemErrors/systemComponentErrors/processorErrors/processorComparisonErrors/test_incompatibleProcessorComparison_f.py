"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorComparisonErrors.incompatibleProcessorComparison import *

class Test_incompatibleProcessorComparison_f(unittest.TestCase):
    """
        functional testing class of the IncompatibleProcessorComparison

            attribute:
                incompatibleProcessorComparison: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_incompatibleProcessorComparison(self, readOnly: bool = False):
        return IncompatibleProcessorComparison(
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
            eventType="incompatibleProcessorComparison",
            event="incompatible processor comparison",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="IncompatibleProcessorComparison",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="IncompatibleProcessorComparison",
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
            self.incompatibleProcessorComparison = self.build_incompatibleProcessorComparison()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.incompatibleProcessorComparison.set_target_from_instance(source) == True
        assert self.incompatibleProcessorComparison.targetId == 55
        assert self.incompatibleProcessorComparison.targetClassUuid == source.uuid
        assert self.incompatibleProcessorComparison.targetComponentName == source.componentName
        assert self.incompatibleProcessorComparison.targetComponentType == source.componentType
        assert self.incompatibleProcessorComparison.targetSystemId == source.systemId
        assert self.incompatibleProcessorComparison.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.incompatibleProcessorComparison.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.incompatibleProcessorComparison.treat() == True
        assert self.incompatibleProcessorComparison.processed == True
        assert self.incompatibleProcessorComparison.untreat() == True
        assert self.incompatibleProcessorComparison.processed == False

        assert self.incompatibleProcessorComparison.lock() == True
        assert self.incompatibleProcessorComparison.set_target_from_instance(source) == False
        assert self.incompatibleProcessorComparison.update({"targetId": 1}) == False
        assert self.incompatibleProcessorComparison.unlock() == True
        assert self.incompatibleProcessorComparison.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.incompatibleProcessorComparison
        except IncompatibleProcessorComparison as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorComparisonError):
            raise self.incompatibleProcessorComparison
        with self.assertRaises(ProcessorError):
            raise self.incompatibleProcessorComparison
        with self.assertRaises(ProcessorEvent):
            raise self.incompatibleProcessorComparison
        with self.assertRaises(IncompatibleSystemComponentComparison):
            raise self.incompatibleProcessorComparison
        with self.assertRaises(SystemComponentComparisonError):
            raise self.incompatibleProcessorComparison
        with self.assertRaises(SystemComponentError):
            raise self.incompatibleProcessorComparison
        with self.assertRaises(SystemComponentEvent):
            raise self.incompatibleProcessorComparison
        with self.assertRaises(ClassComparisonError):
            raise self.incompatibleProcessorComparison
        with self.assertRaises(ClassComparisonEvent):
            raise self.incompatibleProcessorComparison
        with self.assertRaises(ClassError):
            raise self.incompatibleProcessorComparison
        with self.assertRaises(ClassEvent):
            raise self.incompatibleProcessorComparison
        with self.assertRaises(Error):
            raise self.incompatibleProcessorComparison
        with self.assertRaises(Event):
            raise self.incompatibleProcessorComparison
        with self.assertRaises(Exception):
            raise self.incompatibleProcessorComparison

    def test_scenario_serialization_pipeline(self):
        received = self.incompatibleProcessorComparison

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = IncompatibleProcessorComparison.__init_from_bytes__(received.to_bytes())
                received = IncompatibleProcessorComparison.__init_from_json__(received.to_json())

        assert received == self.incompatibleProcessorComparison
        assert received.checksum == self.incompatibleProcessorComparison.checksum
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

        target = IncompatibleProcessorComparison(readOnly=False)
        assert target.from_bytes(self.incompatibleProcessorComparison.to_bytes()) == True
        assert target == self.incompatibleProcessorComparison

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.incompatibleProcessorComparison.to_dict()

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
            alteredIncompatibleProcessorComparison = IncompatibleProcessorComparison(readOnly=False)
            assert alteredIncompatibleProcessorComparison.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredIncompatibleProcessorComparison.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.incompatibleProcessorComparison.clone(readOnly=False)
        assert clone != self.incompatibleProcessorComparison

        clone._uuid = self.incompatibleProcessorComparison.uuid
        clone._instantiationDatetime = self.incompatibleProcessorComparison.instantiationDatetime
        clone._lastModificationDatetime = self.incompatibleProcessorComparison.lastModificationDatetime
        assert clone == self.incompatibleProcessorComparison
        assert self.incompatibleProcessorComparison.diff(clone) == {}

        clone.targetId = 88
        assert self.incompatibleProcessorComparison.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = IncompatibleProcessorComparison(readOnly=False)
        checksum = target.checksum
        corrupted = self.incompatibleProcessorComparison.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.incompatibleProcessorComparison.to_dict()) == True
        assert target.checksum == self.incompatibleProcessorComparison.checksum
