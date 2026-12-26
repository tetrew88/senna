"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedRefreshProcessor import *

class Test_failedRefreshProcessor_f(unittest.TestCase):
    """
        functional testing class of the FailedRefreshProcessor

            attribute:
                failedRefreshProcessor: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedRefreshProcessor(self, readOnly: bool = False):
        return FailedRefreshProcessor(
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
            eventType="failedRefreshProcessor",
            event="failed refresh processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRefreshProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRefreshProcessor",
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
            self.failedRefreshProcessor = self.build_failedRefreshProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedRefreshProcessor.set_target_from_instance(source) == True
        assert self.failedRefreshProcessor.targetId == 55
        assert self.failedRefreshProcessor.targetClassUuid == source.uuid
        assert self.failedRefreshProcessor.targetComponentName == source.componentName
        assert self.failedRefreshProcessor.targetComponentType == source.componentType
        assert self.failedRefreshProcessor.targetSystemId == source.systemId
        assert self.failedRefreshProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedRefreshProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedRefreshProcessor.treat() == True
        assert self.failedRefreshProcessor.processed == True
        assert self.failedRefreshProcessor.untreat() == True
        assert self.failedRefreshProcessor.processed == False

        assert self.failedRefreshProcessor.lock() == True
        assert self.failedRefreshProcessor.set_target_from_instance(source) == False
        assert self.failedRefreshProcessor.update({"targetId": 1}) == False
        assert self.failedRefreshProcessor.unlock() == True
        assert self.failedRefreshProcessor.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedRefreshProcessor
        except FailedRefreshProcessor as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorLifeCycleError):
            raise self.failedRefreshProcessor
        with self.assertRaises(ProcessorError):
            raise self.failedRefreshProcessor
        with self.assertRaises(ProcessorEvent):
            raise self.failedRefreshProcessor
        with self.assertRaises(FailedRefreshSystemComponent):
            raise self.failedRefreshProcessor
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedRefreshProcessor
        with self.assertRaises(SystemComponentError):
            raise self.failedRefreshProcessor
        with self.assertRaises(SystemComponentEvent):
            raise self.failedRefreshProcessor
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedRefreshProcessor
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedRefreshProcessor
        with self.assertRaises(ClassError):
            raise self.failedRefreshProcessor
        with self.assertRaises(ClassEvent):
            raise self.failedRefreshProcessor
        with self.assertRaises(Error):
            raise self.failedRefreshProcessor
        with self.assertRaises(Event):
            raise self.failedRefreshProcessor
        with self.assertRaises(Exception):
            raise self.failedRefreshProcessor

    def test_scenario_serialization_pipeline(self):
        received = self.failedRefreshProcessor

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedRefreshProcessor.__init_from_bytes__(received.to_bytes())
                received = FailedRefreshProcessor.__init_from_json__(received.to_json())

        assert received == self.failedRefreshProcessor
        assert received.checksum == self.failedRefreshProcessor.checksum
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

        target = FailedRefreshProcessor(readOnly=False)
        assert target.from_bytes(self.failedRefreshProcessor.to_bytes()) == True
        assert target == self.failedRefreshProcessor

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedRefreshProcessor.to_dict()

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
            alteredFailedRefreshProcessor = FailedRefreshProcessor(readOnly=False)
            assert alteredFailedRefreshProcessor.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedRefreshProcessor.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedRefreshProcessor.clone(readOnly=False)
        assert clone != self.failedRefreshProcessor

        clone._uuid = self.failedRefreshProcessor.uuid
        clone._instantiationDatetime = self.failedRefreshProcessor.instantiationDatetime
        clone._lastModificationDatetime = self.failedRefreshProcessor.lastModificationDatetime
        assert clone == self.failedRefreshProcessor
        assert self.failedRefreshProcessor.diff(clone) == {}

        clone.targetId = 88
        assert self.failedRefreshProcessor.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedRefreshProcessor(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedRefreshProcessor.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedRefreshProcessor.to_dict()) == True
        assert target.checksum == self.failedRefreshProcessor.checksum
