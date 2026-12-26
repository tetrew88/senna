"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorInactiveError import *

class Test_processorInactiveError_f(unittest.TestCase):
    """
        functional testing class of the ProcessorInactiveError

            attribute:
                processorInactiveError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorInactiveError(self, readOnly: bool = False):
        return ProcessorInactiveError(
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
            eventType="processorInactiveError",
            event="processor inactive error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorInactiveError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorInactiveError",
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
            self.processorInactiveError = self.build_processorInactiveError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorInactiveError.set_target_from_instance(source) == True
        assert self.processorInactiveError.targetId == 55
        assert self.processorInactiveError.targetClassUuid == source.uuid
        assert self.processorInactiveError.targetComponentName == source.componentName
        assert self.processorInactiveError.targetComponentType == source.componentType
        assert self.processorInactiveError.targetSystemId == source.systemId
        assert self.processorInactiveError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorInactiveError.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorInactiveError.treat() == True
        assert self.processorInactiveError.processed == True
        assert self.processorInactiveError.untreat() == True
        assert self.processorInactiveError.processed == False

        assert self.processorInactiveError.lock() == True
        assert self.processorInactiveError.set_target_from_instance(source) == False
        assert self.processorInactiveError.update({"targetId": 1}) == False
        assert self.processorInactiveError.unlock() == True
        assert self.processorInactiveError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorInactiveError
        except ProcessorInactiveError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStateError):
            raise self.processorInactiveError
        with self.assertRaises(ProcessorError):
            raise self.processorInactiveError
        with self.assertRaises(ProcessorEvent):
            raise self.processorInactiveError
        with self.assertRaises(SystemComponentInactiveError):
            raise self.processorInactiveError
        with self.assertRaises(SystemComponentStateError):
            raise self.processorInactiveError
        with self.assertRaises(SystemComponentError):
            raise self.processorInactiveError
        with self.assertRaises(SystemComponentEvent):
            raise self.processorInactiveError
        with self.assertRaises(ClassStateError):
            raise self.processorInactiveError
        with self.assertRaises(ClassStateEvent):
            raise self.processorInactiveError
        with self.assertRaises(ClassError):
            raise self.processorInactiveError
        with self.assertRaises(ClassEvent):
            raise self.processorInactiveError
        with self.assertRaises(Error):
            raise self.processorInactiveError
        with self.assertRaises(Event):
            raise self.processorInactiveError
        with self.assertRaises(Exception):
            raise self.processorInactiveError

    def test_scenario_serialization_pipeline(self):
        received = self.processorInactiveError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorInactiveError.__init_from_bytes__(received.to_bytes())
                received = ProcessorInactiveError.__init_from_json__(received.to_json())

        assert received == self.processorInactiveError
        assert received.checksum == self.processorInactiveError.checksum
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

        target = ProcessorInactiveError(readOnly=False)
        assert target.from_bytes(self.processorInactiveError.to_bytes()) == True
        assert target == self.processorInactiveError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorInactiveError.to_dict()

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
            alteredProcessorInactiveError = ProcessorInactiveError(readOnly=False)
            assert alteredProcessorInactiveError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorInactiveError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorInactiveError.clone(readOnly=False)
        assert clone != self.processorInactiveError

        clone._uuid = self.processorInactiveError.uuid
        clone._instantiationDatetime = self.processorInactiveError.instantiationDatetime
        clone._lastModificationDatetime = self.processorInactiveError.lastModificationDatetime
        assert clone == self.processorInactiveError
        assert self.processorInactiveError.diff(clone) == {}

        clone.targetId = 88
        assert self.processorInactiveError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorInactiveError(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorInactiveError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorInactiveError.to_dict()) == True
        assert target.checksum == self.processorInactiveError.checksum
