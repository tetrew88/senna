"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedUnlockProcessor import *

class Test_failedUnlockProcessor_f(unittest.TestCase):
    """
        functional testing class of the FailedUnlockProcessor

            attribute:
                failedUnlockProcessor: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUnlockProcessor(self, readOnly: bool = False):
        return FailedUnlockProcessor(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="failedUnlockProcessor",
            event="failed unlock processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnlockProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnlockProcessor",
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
            self.failedUnlockProcessor = self.build_failedUnlockProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUnlockProcessor.set_target_from_instance(source) == True
        assert self.failedUnlockProcessor.targetId == 55
        assert self.failedUnlockProcessor.targetClassUuid == source.uuid
        assert self.failedUnlockProcessor.targetComponentName == source.componentName
        assert self.failedUnlockProcessor.targetComponentType == source.componentType
        assert self.failedUnlockProcessor.targetSystemId == source.systemId
        assert self.failedUnlockProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUnlockProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedUnlockProcessor.treat() == True
        assert self.failedUnlockProcessor.processed == True
        assert self.failedUnlockProcessor.untreat() == True
        assert self.failedUnlockProcessor.processed == False

        assert self.failedUnlockProcessor.lock() == True
        assert self.failedUnlockProcessor.set_target_from_instance(source) == False
        assert self.failedUnlockProcessor.update({"targetId": 1}) == False
        assert self.failedUnlockProcessor.unlock() == True
        assert self.failedUnlockProcessor.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUnlockProcessor
        except FailedUnlockProcessor as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStateError):
            raise self.failedUnlockProcessor
        with self.assertRaises(ProcessorError):
            raise self.failedUnlockProcessor
        with self.assertRaises(ProcessorEvent):
            raise self.failedUnlockProcessor
        with self.assertRaises(FailedUnlockSystemComponent):
            raise self.failedUnlockProcessor
        with self.assertRaises(SystemComponentStateError):
            raise self.failedUnlockProcessor
        with self.assertRaises(SystemComponentError):
            raise self.failedUnlockProcessor
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUnlockProcessor
        with self.assertRaises(ClassStateError):
            raise self.failedUnlockProcessor
        with self.assertRaises(ClassStateEvent):
            raise self.failedUnlockProcessor
        with self.assertRaises(ClassError):
            raise self.failedUnlockProcessor
        with self.assertRaises(ClassEvent):
            raise self.failedUnlockProcessor
        with self.assertRaises(Error):
            raise self.failedUnlockProcessor
        with self.assertRaises(Event):
            raise self.failedUnlockProcessor
        with self.assertRaises(Exception):
            raise self.failedUnlockProcessor

    def test_scenario_serialization_pipeline(self):
        received = self.failedUnlockProcessor

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUnlockProcessor.__init_from_bytes__(received.to_bytes())
                received = FailedUnlockProcessor.__init_from_json__(received.to_json())

        assert received == self.failedUnlockProcessor
        assert received.checksum == self.failedUnlockProcessor.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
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

        target = FailedUnlockProcessor(readOnly=False)
        assert target.from_bytes(self.failedUnlockProcessor.to_bytes()) == True
        assert target == self.failedUnlockProcessor

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUnlockProcessor.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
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
            alteredFailedUnlockProcessor = FailedUnlockProcessor(readOnly=False)
            assert alteredFailedUnlockProcessor.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUnlockProcessor.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUnlockProcessor.clone(readOnly=False)
        assert clone != self.failedUnlockProcessor

        clone._uuid = self.failedUnlockProcessor.uuid
        clone._instantiationDatetime = self.failedUnlockProcessor.instantiationDatetime
        clone._lastModificationDatetime = self.failedUnlockProcessor.lastModificationDatetime
        assert clone == self.failedUnlockProcessor
        assert self.failedUnlockProcessor.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUnlockProcessor.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUnlockProcessor(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUnlockProcessor.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUnlockProcessor.to_dict()) == True
        assert target.checksum == self.failedUnlockProcessor.checksum
