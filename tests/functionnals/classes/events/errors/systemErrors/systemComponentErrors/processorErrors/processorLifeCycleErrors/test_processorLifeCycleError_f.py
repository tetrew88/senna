"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.processorLifeCycleError import *

class Test_processorLifeCycleError_f(unittest.TestCase):
    """
        functional testing class of the ProcessorLifeCycleError

            attribute:
                processorLifeCycleError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorLifeCycleError(self, readOnly: bool = False):
        return ProcessorLifeCycleError(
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
            eventType="processorLifeCycleError",
            event="processor life cycle error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorLifeCycleError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorLifeCycleError",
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
            self.processorLifeCycleError = self.build_processorLifeCycleError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorLifeCycleError.set_target_from_instance(source) == True
        assert self.processorLifeCycleError.targetId == 55
        assert self.processorLifeCycleError.targetClassUuid == source.uuid
        assert self.processorLifeCycleError.targetComponentName == source.componentName
        assert self.processorLifeCycleError.targetComponentType == source.componentType
        assert self.processorLifeCycleError.targetSystemId == source.systemId
        assert self.processorLifeCycleError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorLifeCycleError.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorLifeCycleError.treat() == True
        assert self.processorLifeCycleError.processed == True
        assert self.processorLifeCycleError.untreat() == True
        assert self.processorLifeCycleError.processed == False

        assert self.processorLifeCycleError.lock() == True
        assert self.processorLifeCycleError.set_target_from_instance(source) == False
        assert self.processorLifeCycleError.update({"targetId": 1}) == False
        assert self.processorLifeCycleError.unlock() == True
        assert self.processorLifeCycleError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorLifeCycleError
        except ProcessorLifeCycleError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorError):
            raise self.processorLifeCycleError
        with self.assertRaises(ProcessorEvent):
            raise self.processorLifeCycleError
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.processorLifeCycleError
        with self.assertRaises(SystemComponentError):
            raise self.processorLifeCycleError
        with self.assertRaises(SystemComponentEvent):
            raise self.processorLifeCycleError
        with self.assertRaises(ClassLifeCycleError):
            raise self.processorLifeCycleError
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.processorLifeCycleError
        with self.assertRaises(ClassError):
            raise self.processorLifeCycleError
        with self.assertRaises(ClassEvent):
            raise self.processorLifeCycleError
        with self.assertRaises(Error):
            raise self.processorLifeCycleError
        with self.assertRaises(Event):
            raise self.processorLifeCycleError
        with self.assertRaises(Exception):
            raise self.processorLifeCycleError

    def test_scenario_serialization_pipeline(self):
        received = self.processorLifeCycleError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorLifeCycleError.__init_from_bytes__(received.to_bytes())
                received = ProcessorLifeCycleError.__init_from_json__(received.to_json())

        assert received == self.processorLifeCycleError
        assert received.checksum == self.processorLifeCycleError.checksum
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

        target = ProcessorLifeCycleError(readOnly=False)
        assert target.from_bytes(self.processorLifeCycleError.to_bytes()) == True
        assert target == self.processorLifeCycleError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorLifeCycleError.to_dict()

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
            alteredProcessorLifeCycleError = ProcessorLifeCycleError(readOnly=False)
            assert alteredProcessorLifeCycleError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorLifeCycleError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorLifeCycleError.clone(readOnly=False)
        assert clone != self.processorLifeCycleError

        clone._uuid = self.processorLifeCycleError.uuid
        clone._instantiationDatetime = self.processorLifeCycleError.instantiationDatetime
        clone._lastModificationDatetime = self.processorLifeCycleError.lastModificationDatetime
        assert clone == self.processorLifeCycleError
        assert self.processorLifeCycleError.diff(clone) == {}

        clone.targetId = 88
        assert self.processorLifeCycleError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorLifeCycleError(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorLifeCycleError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorLifeCycleError.to_dict()) == True
        assert target.checksum == self.processorLifeCycleError.checksum
