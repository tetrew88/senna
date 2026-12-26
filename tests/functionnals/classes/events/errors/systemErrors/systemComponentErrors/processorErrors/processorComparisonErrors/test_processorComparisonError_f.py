"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorComparisonErrors.processorComparisonError import *

class Test_processorComparisonError_f(unittest.TestCase):
    """
        functional testing class of the ProcessorComparisonError

            attribute:
                processorComparisonError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorComparisonError(self, readOnly: bool = False):
        return ProcessorComparisonError(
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
            eventType="processorComparisonError",
            event="processor comparison error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorComparisonError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorComparisonError",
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
            self.processorComparisonError = self.build_processorComparisonError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorComparisonError.set_target_from_instance(source) == True
        assert self.processorComparisonError.targetId == 55
        assert self.processorComparisonError.targetClassUuid == source.uuid
        assert self.processorComparisonError.targetComponentName == source.componentName
        assert self.processorComparisonError.targetComponentType == source.componentType
        assert self.processorComparisonError.targetSystemId == source.systemId
        assert self.processorComparisonError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorComparisonError.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorComparisonError.treat() == True
        assert self.processorComparisonError.processed == True
        assert self.processorComparisonError.untreat() == True
        assert self.processorComparisonError.processed == False

        assert self.processorComparisonError.lock() == True
        assert self.processorComparisonError.set_target_from_instance(source) == False
        assert self.processorComparisonError.update({"targetId": 1}) == False
        assert self.processorComparisonError.unlock() == True
        assert self.processorComparisonError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorComparisonError
        except ProcessorComparisonError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorError):
            raise self.processorComparisonError
        with self.assertRaises(ProcessorEvent):
            raise self.processorComparisonError
        with self.assertRaises(SystemComponentComparisonError):
            raise self.processorComparisonError
        with self.assertRaises(SystemComponentError):
            raise self.processorComparisonError
        with self.assertRaises(SystemComponentEvent):
            raise self.processorComparisonError
        with self.assertRaises(ClassComparisonError):
            raise self.processorComparisonError
        with self.assertRaises(ClassComparisonEvent):
            raise self.processorComparisonError
        with self.assertRaises(ClassError):
            raise self.processorComparisonError
        with self.assertRaises(ClassEvent):
            raise self.processorComparisonError
        with self.assertRaises(Error):
            raise self.processorComparisonError
        with self.assertRaises(Event):
            raise self.processorComparisonError
        with self.assertRaises(Exception):
            raise self.processorComparisonError

    def test_scenario_serialization_pipeline(self):
        received = self.processorComparisonError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorComparisonError.__init_from_bytes__(received.to_bytes())
                received = ProcessorComparisonError.__init_from_json__(received.to_json())

        assert received == self.processorComparisonError
        assert received.checksum == self.processorComparisonError.checksum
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

        target = ProcessorComparisonError(readOnly=False)
        assert target.from_bytes(self.processorComparisonError.to_bytes()) == True
        assert target == self.processorComparisonError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorComparisonError.to_dict()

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
            alteredProcessorComparisonError = ProcessorComparisonError(readOnly=False)
            assert alteredProcessorComparisonError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorComparisonError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorComparisonError.clone(readOnly=False)
        assert clone != self.processorComparisonError

        clone._uuid = self.processorComparisonError.uuid
        clone._instantiationDatetime = self.processorComparisonError.instantiationDatetime
        clone._lastModificationDatetime = self.processorComparisonError.lastModificationDatetime
        assert clone == self.processorComparisonError
        assert self.processorComparisonError.diff(clone) == {}

        clone.targetId = 88
        assert self.processorComparisonError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorComparisonError(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorComparisonError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorComparisonError.to_dict()) == True
        assert target.checksum == self.processorComparisonError.checksum
