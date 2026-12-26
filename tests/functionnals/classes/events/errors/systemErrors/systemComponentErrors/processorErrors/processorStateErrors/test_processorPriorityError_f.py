"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorPriorityError import *

class Test_processorPriorityError_f(unittest.TestCase):
    """
        functional testing class of the ProcessorPriorityError

            attribute:
                processorPriorityError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorPriorityError(self, readOnly: bool = False):
        return ProcessorPriorityError(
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
            eventType="processorPriorityError",
            event="processor priority error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorPriorityError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorPriorityError",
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
            self.processorPriorityError = self.build_processorPriorityError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorPriorityError.set_target_from_instance(source) == True
        assert self.processorPriorityError.targetId == 55
        assert self.processorPriorityError.targetClassUuid == source.uuid
        assert self.processorPriorityError.targetComponentName == source.componentName
        assert self.processorPriorityError.targetComponentType == source.componentType
        assert self.processorPriorityError.targetSystemId == source.systemId
        assert self.processorPriorityError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorPriorityError.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorPriorityError.treat() == True
        assert self.processorPriorityError.processed == True
        assert self.processorPriorityError.untreat() == True
        assert self.processorPriorityError.processed == False

        assert self.processorPriorityError.lock() == True
        assert self.processorPriorityError.set_target_from_instance(source) == False
        assert self.processorPriorityError.update({"targetId": 1}) == False
        assert self.processorPriorityError.unlock() == True
        assert self.processorPriorityError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorPriorityError
        except ProcessorPriorityError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStateError):
            raise self.processorPriorityError
        with self.assertRaises(ProcessorError):
            raise self.processorPriorityError
        with self.assertRaises(ProcessorEvent):
            raise self.processorPriorityError
        with self.assertRaises(SystemComponentPriorityError):
            raise self.processorPriorityError
        with self.assertRaises(SystemComponentStateError):
            raise self.processorPriorityError
        with self.assertRaises(SystemComponentError):
            raise self.processorPriorityError
        with self.assertRaises(SystemComponentEvent):
            raise self.processorPriorityError
        with self.assertRaises(ClassStateError):
            raise self.processorPriorityError
        with self.assertRaises(ClassStateEvent):
            raise self.processorPriorityError
        with self.assertRaises(ClassError):
            raise self.processorPriorityError
        with self.assertRaises(ClassEvent):
            raise self.processorPriorityError
        with self.assertRaises(Error):
            raise self.processorPriorityError
        with self.assertRaises(Event):
            raise self.processorPriorityError
        with self.assertRaises(Exception):
            raise self.processorPriorityError

    def test_scenario_serialization_pipeline(self):
        received = self.processorPriorityError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorPriorityError.__init_from_bytes__(received.to_bytes())
                received = ProcessorPriorityError.__init_from_json__(received.to_json())

        assert received == self.processorPriorityError
        assert received.checksum == self.processorPriorityError.checksum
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

        target = ProcessorPriorityError(readOnly=False)
        assert target.from_bytes(self.processorPriorityError.to_bytes()) == True
        assert target == self.processorPriorityError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorPriorityError.to_dict()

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
            alteredProcessorPriorityError = ProcessorPriorityError(readOnly=False)
            assert alteredProcessorPriorityError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorPriorityError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorPriorityError.clone(readOnly=False)
        assert clone != self.processorPriorityError

        clone._uuid = self.processorPriorityError.uuid
        clone._instantiationDatetime = self.processorPriorityError.instantiationDatetime
        clone._lastModificationDatetime = self.processorPriorityError.lastModificationDatetime
        assert clone == self.processorPriorityError
        assert self.processorPriorityError.diff(clone) == {}

        clone.targetId = 88
        assert self.processorPriorityError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorPriorityError(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorPriorityError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorPriorityError.to_dict()) == True
        assert target.checksum == self.processorPriorityError.checksum
