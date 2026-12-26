"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedDisableProcessor import *

class Test_failedDisableProcessor_f(unittest.TestCase):
    """
        functional testing class of the FailedDisableProcessor

            attribute:
                failedDisableProcessor: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedDisableProcessor(self, readOnly: bool = False):
        return FailedDisableProcessor(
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
            eventType="failedDisableProcessor",
            event="failed disable processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedDisableProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedDisableProcessor",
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
            self.failedDisableProcessor = self.build_failedDisableProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedDisableProcessor.set_target_from_instance(source) == True
        assert self.failedDisableProcessor.targetId == 55
        assert self.failedDisableProcessor.targetClassUuid == source.uuid
        assert self.failedDisableProcessor.targetComponentName == source.componentName
        assert self.failedDisableProcessor.targetComponentType == source.componentType
        assert self.failedDisableProcessor.targetSystemId == source.systemId
        assert self.failedDisableProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedDisableProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedDisableProcessor.treat() == True
        assert self.failedDisableProcessor.processed == True
        assert self.failedDisableProcessor.untreat() == True
        assert self.failedDisableProcessor.processed == False

        assert self.failedDisableProcessor.lock() == True
        assert self.failedDisableProcessor.set_target_from_instance(source) == False
        assert self.failedDisableProcessor.update({"targetId": 1}) == False
        assert self.failedDisableProcessor.unlock() == True
        assert self.failedDisableProcessor.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedDisableProcessor
        except FailedDisableProcessor as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStateError):
            raise self.failedDisableProcessor
        with self.assertRaises(ProcessorError):
            raise self.failedDisableProcessor
        with self.assertRaises(ProcessorEvent):
            raise self.failedDisableProcessor
        with self.assertRaises(FailedDisableSystemComponent):
            raise self.failedDisableProcessor
        with self.assertRaises(SystemComponentStateError):
            raise self.failedDisableProcessor
        with self.assertRaises(SystemComponentError):
            raise self.failedDisableProcessor
        with self.assertRaises(SystemComponentEvent):
            raise self.failedDisableProcessor
        with self.assertRaises(ClassStateError):
            raise self.failedDisableProcessor
        with self.assertRaises(ClassStateEvent):
            raise self.failedDisableProcessor
        with self.assertRaises(ClassError):
            raise self.failedDisableProcessor
        with self.assertRaises(ClassEvent):
            raise self.failedDisableProcessor
        with self.assertRaises(Error):
            raise self.failedDisableProcessor
        with self.assertRaises(Event):
            raise self.failedDisableProcessor
        with self.assertRaises(Exception):
            raise self.failedDisableProcessor

    def test_scenario_serialization_pipeline(self):
        received = self.failedDisableProcessor

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedDisableProcessor.__init_from_bytes__(received.to_bytes())
                received = FailedDisableProcessor.__init_from_json__(received.to_json())

        assert received == self.failedDisableProcessor
        assert received.checksum == self.failedDisableProcessor.checksum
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

        target = FailedDisableProcessor(readOnly=False)
        assert target.from_bytes(self.failedDisableProcessor.to_bytes()) == True
        assert target == self.failedDisableProcessor

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedDisableProcessor.to_dict()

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
            alteredFailedDisableProcessor = FailedDisableProcessor(readOnly=False)
            assert alteredFailedDisableProcessor.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedDisableProcessor.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedDisableProcessor.clone(readOnly=False)
        assert clone != self.failedDisableProcessor

        clone._uuid = self.failedDisableProcessor.uuid
        clone._instantiationDatetime = self.failedDisableProcessor.instantiationDatetime
        clone._lastModificationDatetime = self.failedDisableProcessor.lastModificationDatetime
        assert clone == self.failedDisableProcessor
        assert self.failedDisableProcessor.diff(clone) == {}

        clone.targetId = 88
        assert self.failedDisableProcessor.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedDisableProcessor(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedDisableProcessor.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedDisableProcessor.to_dict()) == True
        assert target.checksum == self.failedDisableProcessor.checksum
