"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorReadOnlyError import *

class Test_processorReadOnlyError_f(unittest.TestCase):
    """
        functional testing class of the ProcessorReadOnlyError

            attribute:
                processorReadOnlyError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorReadOnlyError(self, readOnly: bool = False):
        return ProcessorReadOnlyError(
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
            eventType="processorReadOnlyError",
            event="processor read only error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorReadOnlyError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorReadOnlyError",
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
            self.processorReadOnlyError = self.build_processorReadOnlyError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorReadOnlyError.set_target_from_instance(source) == True
        assert self.processorReadOnlyError.targetId == 55
        assert self.processorReadOnlyError.targetClassUuid == source.uuid
        assert self.processorReadOnlyError.targetComponentName == source.componentName
        assert self.processorReadOnlyError.targetComponentType == source.componentType
        assert self.processorReadOnlyError.targetSystemId == source.systemId
        assert self.processorReadOnlyError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorReadOnlyError.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorReadOnlyError.treat() == True
        assert self.processorReadOnlyError.processed == True
        assert self.processorReadOnlyError.untreat() == True
        assert self.processorReadOnlyError.processed == False

        assert self.processorReadOnlyError.lock() == True
        assert self.processorReadOnlyError.set_target_from_instance(source) == False
        assert self.processorReadOnlyError.update({"targetId": 1}) == False
        assert self.processorReadOnlyError.unlock() == True
        assert self.processorReadOnlyError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorReadOnlyError
        except ProcessorReadOnlyError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStateError):
            raise self.processorReadOnlyError
        with self.assertRaises(ProcessorError):
            raise self.processorReadOnlyError
        with self.assertRaises(ProcessorEvent):
            raise self.processorReadOnlyError
        with self.assertRaises(SystemComponentReadOnlyError):
            raise self.processorReadOnlyError
        with self.assertRaises(SystemComponentStateError):
            raise self.processorReadOnlyError
        with self.assertRaises(SystemComponentError):
            raise self.processorReadOnlyError
        with self.assertRaises(SystemComponentEvent):
            raise self.processorReadOnlyError
        with self.assertRaises(ClassStateError):
            raise self.processorReadOnlyError
        with self.assertRaises(ClassStateEvent):
            raise self.processorReadOnlyError
        with self.assertRaises(ClassError):
            raise self.processorReadOnlyError
        with self.assertRaises(ClassEvent):
            raise self.processorReadOnlyError
        with self.assertRaises(Error):
            raise self.processorReadOnlyError
        with self.assertRaises(Event):
            raise self.processorReadOnlyError
        with self.assertRaises(Exception):
            raise self.processorReadOnlyError

    def test_scenario_serialization_pipeline(self):
        received = self.processorReadOnlyError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorReadOnlyError.__init_from_bytes__(received.to_bytes())
                received = ProcessorReadOnlyError.__init_from_json__(received.to_json())

        assert received == self.processorReadOnlyError
        assert received.checksum == self.processorReadOnlyError.checksum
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

        target = ProcessorReadOnlyError(readOnly=False)
        assert target.from_bytes(self.processorReadOnlyError.to_bytes()) == True
        assert target == self.processorReadOnlyError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorReadOnlyError.to_dict()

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
            alteredProcessorReadOnlyError = ProcessorReadOnlyError(readOnly=False)
            assert alteredProcessorReadOnlyError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorReadOnlyError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorReadOnlyError.clone(readOnly=False)
        assert clone != self.processorReadOnlyError

        clone._uuid = self.processorReadOnlyError.uuid
        clone._instantiationDatetime = self.processorReadOnlyError.instantiationDatetime
        clone._lastModificationDatetime = self.processorReadOnlyError.lastModificationDatetime
        assert clone == self.processorReadOnlyError
        assert self.processorReadOnlyError.diff(clone) == {}

        clone.targetId = 88
        assert self.processorReadOnlyError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorReadOnlyError(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorReadOnlyError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorReadOnlyError.to_dict()) == True
        assert target.checksum == self.processorReadOnlyError.checksum
