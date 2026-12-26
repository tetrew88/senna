"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorStateError import *

class Test_processorStateError_f(unittest.TestCase):
    """
        functional testing class of the ProcessorStateError

            attribute:
                processorStateError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorStateError(self, readOnly: bool = False):
        return ProcessorStateError(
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
            eventType="processorStateError",
            event="processor state error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorStateError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorStateError",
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
            self.processorStateError = self.build_processorStateError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorStateError.set_target_from_instance(source) == True
        assert self.processorStateError.targetId == 55
        assert self.processorStateError.targetClassUuid == source.uuid
        assert self.processorStateError.targetComponentName == source.componentName
        assert self.processorStateError.targetComponentType == source.componentType
        assert self.processorStateError.targetSystemId == source.systemId
        assert self.processorStateError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorStateError.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorStateError.treat() == True
        assert self.processorStateError.processed == True
        assert self.processorStateError.untreat() == True
        assert self.processorStateError.processed == False

        assert self.processorStateError.lock() == True
        assert self.processorStateError.set_target_from_instance(source) == False
        assert self.processorStateError.update({"targetId": 1}) == False
        assert self.processorStateError.unlock() == True
        assert self.processorStateError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorStateError
        except ProcessorStateError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorError):
            raise self.processorStateError
        with self.assertRaises(ProcessorEvent):
            raise self.processorStateError
        with self.assertRaises(SystemComponentStateError):
            raise self.processorStateError
        with self.assertRaises(SystemComponentError):
            raise self.processorStateError
        with self.assertRaises(SystemComponentEvent):
            raise self.processorStateError
        with self.assertRaises(ClassStateError):
            raise self.processorStateError
        with self.assertRaises(ClassStateEvent):
            raise self.processorStateError
        with self.assertRaises(ClassError):
            raise self.processorStateError
        with self.assertRaises(ClassEvent):
            raise self.processorStateError
        with self.assertRaises(Error):
            raise self.processorStateError
        with self.assertRaises(Event):
            raise self.processorStateError
        with self.assertRaises(Exception):
            raise self.processorStateError

    def test_scenario_serialization_pipeline(self):
        received = self.processorStateError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorStateError.__init_from_bytes__(received.to_bytes())
                received = ProcessorStateError.__init_from_json__(received.to_json())

        assert received == self.processorStateError
        assert received.checksum == self.processorStateError.checksum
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

        target = ProcessorStateError(readOnly=False)
        assert target.from_bytes(self.processorStateError.to_bytes()) == True
        assert target == self.processorStateError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorStateError.to_dict()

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
            alteredProcessorStateError = ProcessorStateError(readOnly=False)
            assert alteredProcessorStateError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorStateError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorStateError.clone(readOnly=False)
        assert clone != self.processorStateError

        clone._uuid = self.processorStateError.uuid
        clone._instantiationDatetime = self.processorStateError.instantiationDatetime
        clone._lastModificationDatetime = self.processorStateError.lastModificationDatetime
        assert clone == self.processorStateError
        assert self.processorStateError.diff(clone) == {}

        clone.targetId = 88
        assert self.processorStateError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorStateError(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorStateError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorStateError.to_dict()) == True
        assert target.checksum == self.processorStateError.checksum
