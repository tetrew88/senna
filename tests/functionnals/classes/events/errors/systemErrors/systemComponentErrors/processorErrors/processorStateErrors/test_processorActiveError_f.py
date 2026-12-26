"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorActiveError import *

class Test_processorActiveError_f(unittest.TestCase):
    """
        functional testing class of the ProcessorActiveError

            attribute:
                processorActiveError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorActiveError(self, readOnly: bool = False):
        return ProcessorActiveError(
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
            eventType="processorActiveError",
            event="processor active error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorActiveError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorActiveError",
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
            self.processorActiveError = self.build_processorActiveError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorActiveError.set_target_from_instance(source) == True
        assert self.processorActiveError.targetId == 55
        assert self.processorActiveError.targetClassUuid == source.uuid
        assert self.processorActiveError.targetComponentName == source.componentName
        assert self.processorActiveError.targetComponentType == source.componentType
        assert self.processorActiveError.targetSystemId == source.systemId
        assert self.processorActiveError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorActiveError.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorActiveError.treat() == True
        assert self.processorActiveError.processed == True
        assert self.processorActiveError.untreat() == True
        assert self.processorActiveError.processed == False

        assert self.processorActiveError.lock() == True
        assert self.processorActiveError.set_target_from_instance(source) == False
        assert self.processorActiveError.update({"targetId": 1}) == False
        assert self.processorActiveError.unlock() == True
        assert self.processorActiveError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorActiveError
        except ProcessorActiveError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStateError):
            raise self.processorActiveError
        with self.assertRaises(ProcessorError):
            raise self.processorActiveError
        with self.assertRaises(ProcessorEvent):
            raise self.processorActiveError
        with self.assertRaises(SystemComponentActiveError):
            raise self.processorActiveError
        with self.assertRaises(SystemComponentStateError):
            raise self.processorActiveError
        with self.assertRaises(SystemComponentError):
            raise self.processorActiveError
        with self.assertRaises(SystemComponentEvent):
            raise self.processorActiveError
        with self.assertRaises(ClassStateError):
            raise self.processorActiveError
        with self.assertRaises(ClassStateEvent):
            raise self.processorActiveError
        with self.assertRaises(ClassError):
            raise self.processorActiveError
        with self.assertRaises(ClassEvent):
            raise self.processorActiveError
        with self.assertRaises(Error):
            raise self.processorActiveError
        with self.assertRaises(Event):
            raise self.processorActiveError
        with self.assertRaises(Exception):
            raise self.processorActiveError

    def test_scenario_serialization_pipeline(self):
        received = self.processorActiveError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorActiveError.__init_from_bytes__(received.to_bytes())
                received = ProcessorActiveError.__init_from_json__(received.to_json())

        assert received == self.processorActiveError
        assert received.checksum == self.processorActiveError.checksum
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

        target = ProcessorActiveError(readOnly=False)
        assert target.from_bytes(self.processorActiveError.to_bytes()) == True
        assert target == self.processorActiveError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorActiveError.to_dict()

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
            alteredProcessorActiveError = ProcessorActiveError(readOnly=False)
            assert alteredProcessorActiveError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorActiveError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorActiveError.clone(readOnly=False)
        assert clone != self.processorActiveError

        clone._uuid = self.processorActiveError.uuid
        clone._instantiationDatetime = self.processorActiveError.instantiationDatetime
        clone._lastModificationDatetime = self.processorActiveError.lastModificationDatetime
        assert clone == self.processorActiveError
        assert self.processorActiveError.diff(clone) == {}

        clone.targetId = 88
        assert self.processorActiveError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorActiveError(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorActiveError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorActiveError.to_dict()) == True
        assert target.checksum == self.processorActiveError.checksum
