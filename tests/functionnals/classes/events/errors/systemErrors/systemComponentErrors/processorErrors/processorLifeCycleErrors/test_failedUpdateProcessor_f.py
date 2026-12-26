"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedUpdateProcessor import *

class Test_failedUpdateProcessor_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessor

            attribute:
                failedUpdateProcessor: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateProcessor(self, readOnly: bool = False):
        return FailedUpdateProcessor(
            id=1,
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
            eventType="failedUpdateProcessor",
            event="failed update processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateProcessor",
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
            self.failedUpdateProcessor = self.build_failedUpdateProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateProcessor.set_target_from_instance(source) == True
        assert self.failedUpdateProcessor.targetId == 55
        assert self.failedUpdateProcessor.targetClassUuid == source.uuid
        assert self.failedUpdateProcessor.targetComponentName == source.componentName
        assert self.failedUpdateProcessor.targetComponentType == source.componentType
        assert self.failedUpdateProcessor.targetSystemId == source.systemId
        assert self.failedUpdateProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUpdateProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedUpdateProcessor.treat() == True
        assert self.failedUpdateProcessor.processed == True
        assert self.failedUpdateProcessor.untreat() == True
        assert self.failedUpdateProcessor.processed == False

        assert self.failedUpdateProcessor.lock() == True
        assert self.failedUpdateProcessor.set_target_from_instance(source) == False
        assert self.failedUpdateProcessor.update({"targetId": 1}) == False
        assert self.failedUpdateProcessor.unlock() == True
        assert self.failedUpdateProcessor.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateProcessor
        except FailedUpdateProcessor as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorLifeCycleError):
            raise self.failedUpdateProcessor
        with self.assertRaises(ProcessorError):
            raise self.failedUpdateProcessor
        with self.assertRaises(ProcessorEvent):
            raise self.failedUpdateProcessor
        with self.assertRaises(FailedUpdateSystemComponent):
            raise self.failedUpdateProcessor
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedUpdateProcessor
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateProcessor
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateProcessor
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedUpdateProcessor
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedUpdateProcessor
        with self.assertRaises(ClassError):
            raise self.failedUpdateProcessor
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateProcessor
        with self.assertRaises(Error):
            raise self.failedUpdateProcessor
        with self.assertRaises(Event):
            raise self.failedUpdateProcessor
        with self.assertRaises(Exception):
            raise self.failedUpdateProcessor

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateProcessor

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateProcessor.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateProcessor.__init_from_json__(received.to_json())

        assert received == self.failedUpdateProcessor
        assert received.checksum == self.failedUpdateProcessor.checksum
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

        target = FailedUpdateProcessor(readOnly=False)
        assert target.from_bytes(self.failedUpdateProcessor.to_bytes()) == True
        assert target == self.failedUpdateProcessor

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateProcessor.to_dict()

        for key, alteredValue in [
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
            alteredFailedUpdateProcessor = FailedUpdateProcessor(readOnly=False)
            assert alteredFailedUpdateProcessor.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateProcessor.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateProcessor.clone(readOnly=False)
        assert clone != self.failedUpdateProcessor

        clone._uuid = self.failedUpdateProcessor.uuid
        clone._instantiationDatetime = self.failedUpdateProcessor.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateProcessor.lastModificationDatetime
        assert clone == self.failedUpdateProcessor
        assert self.failedUpdateProcessor.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateProcessor.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateProcessor(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateProcessor.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateProcessor.to_dict()) == True
        assert target.checksum == self.failedUpdateProcessor.checksum
