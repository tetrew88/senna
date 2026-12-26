"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedActivateProcessor import *

class Test_failedActivateProcessor_f(unittest.TestCase):
    """
        functional testing class of the FailedActivateProcessor

            attribute:
                failedActivateProcessor: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedActivateProcessor(self, readOnly: bool = False):
        return FailedActivateProcessor(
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
            eventType="failedActivateProcessor",
            event="failed activate processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedActivateProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedActivateProcessor",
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
            self.failedActivateProcessor = self.build_failedActivateProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedActivateProcessor.set_target_from_instance(source) == True
        assert self.failedActivateProcessor.targetId == 55
        assert self.failedActivateProcessor.targetClassUuid == source.uuid
        assert self.failedActivateProcessor.targetComponentName == source.componentName
        assert self.failedActivateProcessor.targetComponentType == source.componentType
        assert self.failedActivateProcessor.targetSystemId == source.systemId
        assert self.failedActivateProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedActivateProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedActivateProcessor.treat() == True
        assert self.failedActivateProcessor.processed == True
        assert self.failedActivateProcessor.untreat() == True
        assert self.failedActivateProcessor.processed == False

        assert self.failedActivateProcessor.lock() == True
        assert self.failedActivateProcessor.set_target_from_instance(source) == False
        assert self.failedActivateProcessor.update({"targetId": 1}) == False
        assert self.failedActivateProcessor.unlock() == True
        assert self.failedActivateProcessor.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedActivateProcessor
        except FailedActivateProcessor as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStateError):
            raise self.failedActivateProcessor
        with self.assertRaises(ProcessorError):
            raise self.failedActivateProcessor
        with self.assertRaises(ProcessorEvent):
            raise self.failedActivateProcessor
        with self.assertRaises(FailedActivateSystemComponent):
            raise self.failedActivateProcessor
        with self.assertRaises(SystemComponentStateError):
            raise self.failedActivateProcessor
        with self.assertRaises(SystemComponentError):
            raise self.failedActivateProcessor
        with self.assertRaises(SystemComponentEvent):
            raise self.failedActivateProcessor
        with self.assertRaises(ClassStateError):
            raise self.failedActivateProcessor
        with self.assertRaises(ClassStateEvent):
            raise self.failedActivateProcessor
        with self.assertRaises(ClassError):
            raise self.failedActivateProcessor
        with self.assertRaises(ClassEvent):
            raise self.failedActivateProcessor
        with self.assertRaises(Error):
            raise self.failedActivateProcessor
        with self.assertRaises(Event):
            raise self.failedActivateProcessor
        with self.assertRaises(Exception):
            raise self.failedActivateProcessor

    def test_scenario_serialization_pipeline(self):
        received = self.failedActivateProcessor

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedActivateProcessor.__init_from_bytes__(received.to_bytes())
                received = FailedActivateProcessor.__init_from_json__(received.to_json())

        assert received == self.failedActivateProcessor
        assert received.checksum == self.failedActivateProcessor.checksum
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

        target = FailedActivateProcessor(readOnly=False)
        assert target.from_bytes(self.failedActivateProcessor.to_bytes()) == True
        assert target == self.failedActivateProcessor

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedActivateProcessor.to_dict()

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
            alteredFailedActivateProcessor = FailedActivateProcessor(readOnly=False)
            assert alteredFailedActivateProcessor.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedActivateProcessor.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedActivateProcessor.clone(readOnly=False)
        assert clone != self.failedActivateProcessor

        clone._uuid = self.failedActivateProcessor.uuid
        clone._instantiationDatetime = self.failedActivateProcessor.instantiationDatetime
        clone._lastModificationDatetime = self.failedActivateProcessor.lastModificationDatetime
        assert clone == self.failedActivateProcessor
        assert self.failedActivateProcessor.diff(clone) == {}

        clone.targetId = 88
        assert self.failedActivateProcessor.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedActivateProcessor(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedActivateProcessor.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedActivateProcessor.to_dict()) == True
        assert target.checksum == self.failedActivateProcessor.checksum
