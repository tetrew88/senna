"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorError import *
from classes.systems.systemComponents.processors.mainProcessor import *

class Test_processorError_f(unittest.TestCase):
    """
        functional testing class of the ProcessorError

            attribute:
                processorError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
                main_version_of_the_class
    """

    def build_processorError(self, readOnly: bool = False):
        return ProcessorError(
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
            eventType="processorError",
            event="processor error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorError",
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
            self.processorError = self.build_processorError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorError.set_target_from_instance(source) == True
        assert self.processorError.targetId == 55
        assert self.processorError.targetClassUuid == source.uuid
        assert self.processorError.targetComponentName == source.componentName
        assert self.processorError.targetComponentType == source.componentType
        assert self.processorError.targetSystemId == source.systemId
        assert self.processorError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorError.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorError.treat() == True
        assert self.processorError.processed == True
        assert self.processorError.untreat() == True
        assert self.processorError.processed == False

        assert self.processorError.lock() == True
        assert self.processorError.set_target_from_instance(source) == False
        assert self.processorError.update({"targetId": 1}) == False
        assert self.processorError.unlock() == True
        assert self.processorError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorError
        except ProcessorError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentError):
            raise self.processorError
        with self.assertRaises(ClassError):
            raise self.processorError
        with self.assertRaises(Error):
            raise self.processorError
        with self.assertRaises(ProcessorEvent):
            raise self.processorError
        with self.assertRaises(SystemComponentEvent):
            raise self.processorError
        with self.assertRaises(ClassEvent):
            raise self.processorError
        with self.assertRaises(Event):
            raise self.processorError
        with self.assertRaises(Exception):
            raise self.processorError

    def test_scenario_serialization_pipeline(self):
        received = self.processorError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorError.__init_from_bytes__(received.to_bytes())
                received = ProcessorError.__init_from_json__(received.to_json())

        assert received == self.processorError
        assert received.checksum == self.processorError.checksum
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

        target = ProcessorError(readOnly=False)
        assert target.from_bytes(self.processorError.to_bytes()) == True
        assert target == self.processorError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorError.to_dict()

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
            alteredProcessorError = ProcessorError(readOnly=False)
            assert alteredProcessorError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorError.clone(readOnly=False)
        assert clone != self.processorError

        clone._uuid = self.processorError.uuid
        clone._instantiationDatetime = self.processorError.instantiationDatetime
        clone._lastModificationDatetime = self.processorError.lastModificationDatetime
        assert clone == self.processorError
        assert self.processorError.diff(clone) == {}

        clone.targetId = 88
        assert self.processorError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorError(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorError.to_dict()) == True
        assert target.checksum == self.processorError.checksum

    def test_scenario_main_version_of_the_class(self):
        # the instance of the computer in progress can also be the target
        mainInstance = MainProcessor(id=70)
        assert self.processorError.set_target_from_instance(mainInstance) == True
        assert self.processorError.targetId == 70
        assert self.processorError.targetClassName == "MainProcessor"
        assert self.processorError.isConform == True
