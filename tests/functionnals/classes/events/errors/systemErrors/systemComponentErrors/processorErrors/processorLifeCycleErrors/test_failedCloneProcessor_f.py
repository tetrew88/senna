"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedCloneProcessor import *

class Test_failedCloneProcessor_f(unittest.TestCase):
    """
        functional testing class of the FailedCloneProcessor

            attribute:
                failedCloneProcessor: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCloneProcessor(self, readOnly: bool = False):
        return FailedCloneProcessor(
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
            eventType="failedCloneProcessor",
            event="failed clone processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCloneProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCloneProcessor",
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
            self.failedCloneProcessor = self.build_failedCloneProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCloneProcessor.set_target_from_instance(source) == True
        assert self.failedCloneProcessor.targetId == 55
        assert self.failedCloneProcessor.targetClassUuid == source.uuid
        assert self.failedCloneProcessor.targetComponentName == source.componentName
        assert self.failedCloneProcessor.targetComponentType == source.componentType
        assert self.failedCloneProcessor.targetSystemId == source.systemId
        assert self.failedCloneProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedCloneProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedCloneProcessor.treat() == True
        assert self.failedCloneProcessor.processed == True
        assert self.failedCloneProcessor.untreat() == True
        assert self.failedCloneProcessor.processed == False

        assert self.failedCloneProcessor.lock() == True
        assert self.failedCloneProcessor.set_target_from_instance(source) == False
        assert self.failedCloneProcessor.update({"targetId": 1}) == False
        assert self.failedCloneProcessor.unlock() == True
        assert self.failedCloneProcessor.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCloneProcessor
        except FailedCloneProcessor as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorLifeCycleError):
            raise self.failedCloneProcessor
        with self.assertRaises(ProcessorError):
            raise self.failedCloneProcessor
        with self.assertRaises(ProcessorEvent):
            raise self.failedCloneProcessor
        with self.assertRaises(FailedCloneSystemComponent):
            raise self.failedCloneProcessor
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedCloneProcessor
        with self.assertRaises(SystemComponentError):
            raise self.failedCloneProcessor
        with self.assertRaises(SystemComponentEvent):
            raise self.failedCloneProcessor
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedCloneProcessor
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedCloneProcessor
        with self.assertRaises(ClassError):
            raise self.failedCloneProcessor
        with self.assertRaises(ClassEvent):
            raise self.failedCloneProcessor
        with self.assertRaises(Error):
            raise self.failedCloneProcessor
        with self.assertRaises(Event):
            raise self.failedCloneProcessor
        with self.assertRaises(Exception):
            raise self.failedCloneProcessor

    def test_scenario_serialization_pipeline(self):
        received = self.failedCloneProcessor

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCloneProcessor.__init_from_bytes__(received.to_bytes())
                received = FailedCloneProcessor.__init_from_json__(received.to_json())

        assert received == self.failedCloneProcessor
        assert received.checksum == self.failedCloneProcessor.checksum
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

        target = FailedCloneProcessor(readOnly=False)
        assert target.from_bytes(self.failedCloneProcessor.to_bytes()) == True
        assert target == self.failedCloneProcessor

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCloneProcessor.to_dict()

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
            alteredFailedCloneProcessor = FailedCloneProcessor(readOnly=False)
            assert alteredFailedCloneProcessor.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCloneProcessor.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCloneProcessor.clone(readOnly=False)
        assert clone != self.failedCloneProcessor

        clone._uuid = self.failedCloneProcessor.uuid
        clone._instantiationDatetime = self.failedCloneProcessor.instantiationDatetime
        clone._lastModificationDatetime = self.failedCloneProcessor.lastModificationDatetime
        assert clone == self.failedCloneProcessor
        assert self.failedCloneProcessor.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCloneProcessor.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCloneProcessor(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCloneProcessor.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCloneProcessor.to_dict()) == True
        assert target.checksum == self.failedCloneProcessor.checksum
