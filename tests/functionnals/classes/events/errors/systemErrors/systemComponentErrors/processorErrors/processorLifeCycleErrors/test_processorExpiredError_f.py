"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.processorExpiredError import *

class Test_processorExpiredError_f(unittest.TestCase):
    """
        functional testing class of the ProcessorExpiredError

            attribute:
                processorExpiredError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorExpiredError(self, readOnly: bool = False):
        return ProcessorExpiredError(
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
            eventType="processorExpiredError",
            event="processor expired error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorExpiredError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorExpiredError",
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
            self.processorExpiredError = self.build_processorExpiredError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorExpiredError.set_target_from_instance(source) == True
        assert self.processorExpiredError.targetId == 55
        assert self.processorExpiredError.targetClassUuid == source.uuid
        assert self.processorExpiredError.targetComponentName == source.componentName
        assert self.processorExpiredError.targetComponentType == source.componentType
        assert self.processorExpiredError.targetSystemId == source.systemId
        assert self.processorExpiredError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorExpiredError.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorExpiredError.treat() == True
        assert self.processorExpiredError.processed == True
        assert self.processorExpiredError.untreat() == True
        assert self.processorExpiredError.processed == False

        assert self.processorExpiredError.lock() == True
        assert self.processorExpiredError.set_target_from_instance(source) == False
        assert self.processorExpiredError.update({"targetId": 1}) == False
        assert self.processorExpiredError.unlock() == True
        assert self.processorExpiredError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorExpiredError
        except ProcessorExpiredError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorLifeCycleError):
            raise self.processorExpiredError
        with self.assertRaises(ProcessorError):
            raise self.processorExpiredError
        with self.assertRaises(ProcessorEvent):
            raise self.processorExpiredError
        with self.assertRaises(SystemComponentExpiredError):
            raise self.processorExpiredError
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.processorExpiredError
        with self.assertRaises(SystemComponentError):
            raise self.processorExpiredError
        with self.assertRaises(SystemComponentEvent):
            raise self.processorExpiredError
        with self.assertRaises(ClassLifeCycleError):
            raise self.processorExpiredError
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.processorExpiredError
        with self.assertRaises(ClassError):
            raise self.processorExpiredError
        with self.assertRaises(ClassEvent):
            raise self.processorExpiredError
        with self.assertRaises(Error):
            raise self.processorExpiredError
        with self.assertRaises(Event):
            raise self.processorExpiredError
        with self.assertRaises(Exception):
            raise self.processorExpiredError

    def test_scenario_serialization_pipeline(self):
        received = self.processorExpiredError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorExpiredError.__init_from_bytes__(received.to_bytes())
                received = ProcessorExpiredError.__init_from_json__(received.to_json())

        assert received == self.processorExpiredError
        assert received.checksum == self.processorExpiredError.checksum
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

        target = ProcessorExpiredError(readOnly=False)
        assert target.from_bytes(self.processorExpiredError.to_bytes()) == True
        assert target == self.processorExpiredError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorExpiredError.to_dict()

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
            alteredProcessorExpiredError = ProcessorExpiredError(readOnly=False)
            assert alteredProcessorExpiredError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorExpiredError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorExpiredError.clone(readOnly=False)
        assert clone != self.processorExpiredError

        clone._uuid = self.processorExpiredError.uuid
        clone._instantiationDatetime = self.processorExpiredError.instantiationDatetime
        clone._lastModificationDatetime = self.processorExpiredError.lastModificationDatetime
        assert clone == self.processorExpiredError
        assert self.processorExpiredError.diff(clone) == {}

        clone.targetId = 88
        assert self.processorExpiredError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorExpiredError(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorExpiredError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorExpiredError.to_dict()) == True
        assert target.checksum == self.processorExpiredError.checksum
