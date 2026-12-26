"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedInitializeProcessor import *

class Test_failedInitializeProcessor_f(unittest.TestCase):
    """
        functional testing class of the FailedInitializeProcessor

            attribute:
                failedInitializeProcessor: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedInitializeProcessor(self, readOnly: bool = False):
        return FailedInitializeProcessor(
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
            eventType="failedInitializeProcessor",
            event="failed initialize processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedInitializeProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedInitializeProcessor",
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
            self.failedInitializeProcessor = self.build_failedInitializeProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedInitializeProcessor.set_target_from_instance(source) == True
        assert self.failedInitializeProcessor.targetId == 55
        assert self.failedInitializeProcessor.targetClassUuid == source.uuid
        assert self.failedInitializeProcessor.targetComponentName == source.componentName
        assert self.failedInitializeProcessor.targetComponentType == source.componentType
        assert self.failedInitializeProcessor.targetSystemId == source.systemId
        assert self.failedInitializeProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedInitializeProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedInitializeProcessor.treat() == True
        assert self.failedInitializeProcessor.processed == True
        assert self.failedInitializeProcessor.untreat() == True
        assert self.failedInitializeProcessor.processed == False

        assert self.failedInitializeProcessor.lock() == True
        assert self.failedInitializeProcessor.set_target_from_instance(source) == False
        assert self.failedInitializeProcessor.update({"targetId": 1}) == False
        assert self.failedInitializeProcessor.unlock() == True
        assert self.failedInitializeProcessor.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedInitializeProcessor
        except FailedInitializeProcessor as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorLifeCycleError):
            raise self.failedInitializeProcessor
        with self.assertRaises(ProcessorError):
            raise self.failedInitializeProcessor
        with self.assertRaises(ProcessorEvent):
            raise self.failedInitializeProcessor
        with self.assertRaises(FailedInitializeSystemComponent):
            raise self.failedInitializeProcessor
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedInitializeProcessor
        with self.assertRaises(SystemComponentError):
            raise self.failedInitializeProcessor
        with self.assertRaises(SystemComponentEvent):
            raise self.failedInitializeProcessor
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedInitializeProcessor
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedInitializeProcessor
        with self.assertRaises(ClassError):
            raise self.failedInitializeProcessor
        with self.assertRaises(ClassEvent):
            raise self.failedInitializeProcessor
        with self.assertRaises(Error):
            raise self.failedInitializeProcessor
        with self.assertRaises(Event):
            raise self.failedInitializeProcessor
        with self.assertRaises(Exception):
            raise self.failedInitializeProcessor

    def test_scenario_serialization_pipeline(self):
        received = self.failedInitializeProcessor

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedInitializeProcessor.__init_from_bytes__(received.to_bytes())
                received = FailedInitializeProcessor.__init_from_json__(received.to_json())

        assert received == self.failedInitializeProcessor
        assert received.checksum == self.failedInitializeProcessor.checksum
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

        target = FailedInitializeProcessor(readOnly=False)
        assert target.from_bytes(self.failedInitializeProcessor.to_bytes()) == True
        assert target == self.failedInitializeProcessor

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedInitializeProcessor.to_dict()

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
            alteredFailedInitializeProcessor = FailedInitializeProcessor(readOnly=False)
            assert alteredFailedInitializeProcessor.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedInitializeProcessor.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedInitializeProcessor.clone(readOnly=False)
        assert clone != self.failedInitializeProcessor

        clone._uuid = self.failedInitializeProcessor.uuid
        clone._instantiationDatetime = self.failedInitializeProcessor.instantiationDatetime
        clone._lastModificationDatetime = self.failedInitializeProcessor.lastModificationDatetime
        assert clone == self.failedInitializeProcessor
        assert self.failedInitializeProcessor.diff(clone) == {}

        clone.targetId = 88
        assert self.failedInitializeProcessor.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedInitializeProcessor(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedInitializeProcessor.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedInitializeProcessor.to_dict()) == True
        assert target.checksum == self.failedInitializeProcessor.checksum
