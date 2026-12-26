"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorUnlockedError import *

class Test_processorUnlockedError_f(unittest.TestCase):
    """
        functional testing class of the ProcessorUnlockedError

            attribute:
                processorUnlockedError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorUnlockedError(self, readOnly: bool = False):
        return ProcessorUnlockedError(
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
            eventType="processorUnlockedError",
            event="processor unlocked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorUnlockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorUnlockedError",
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
            self.processorUnlockedError = self.build_processorUnlockedError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorUnlockedError.set_target_from_instance(source) == True
        assert self.processorUnlockedError.targetId == 55
        assert self.processorUnlockedError.targetClassUuid == source.uuid
        assert self.processorUnlockedError.targetComponentName == source.componentName
        assert self.processorUnlockedError.targetComponentType == source.componentType
        assert self.processorUnlockedError.targetSystemId == source.systemId
        assert self.processorUnlockedError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorUnlockedError.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorUnlockedError.treat() == True
        assert self.processorUnlockedError.processed == True
        assert self.processorUnlockedError.untreat() == True
        assert self.processorUnlockedError.processed == False

        assert self.processorUnlockedError.lock() == True
        assert self.processorUnlockedError.set_target_from_instance(source) == False
        assert self.processorUnlockedError.update({"targetId": 1}) == False
        assert self.processorUnlockedError.unlock() == True
        assert self.processorUnlockedError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorUnlockedError
        except ProcessorUnlockedError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStateError):
            raise self.processorUnlockedError
        with self.assertRaises(ProcessorError):
            raise self.processorUnlockedError
        with self.assertRaises(ProcessorEvent):
            raise self.processorUnlockedError
        with self.assertRaises(SystemComponentUnlockedError):
            raise self.processorUnlockedError
        with self.assertRaises(SystemComponentStateError):
            raise self.processorUnlockedError
        with self.assertRaises(SystemComponentError):
            raise self.processorUnlockedError
        with self.assertRaises(SystemComponentEvent):
            raise self.processorUnlockedError
        with self.assertRaises(ClassStateError):
            raise self.processorUnlockedError
        with self.assertRaises(ClassStateEvent):
            raise self.processorUnlockedError
        with self.assertRaises(ClassError):
            raise self.processorUnlockedError
        with self.assertRaises(ClassEvent):
            raise self.processorUnlockedError
        with self.assertRaises(Error):
            raise self.processorUnlockedError
        with self.assertRaises(Event):
            raise self.processorUnlockedError
        with self.assertRaises(Exception):
            raise self.processorUnlockedError

    def test_scenario_serialization_pipeline(self):
        received = self.processorUnlockedError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorUnlockedError.__init_from_bytes__(received.to_bytes())
                received = ProcessorUnlockedError.__init_from_json__(received.to_json())

        assert received == self.processorUnlockedError
        assert received.checksum == self.processorUnlockedError.checksum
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

        target = ProcessorUnlockedError(readOnly=False)
        assert target.from_bytes(self.processorUnlockedError.to_bytes()) == True
        assert target == self.processorUnlockedError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorUnlockedError.to_dict()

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
            alteredProcessorUnlockedError = ProcessorUnlockedError(readOnly=False)
            assert alteredProcessorUnlockedError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorUnlockedError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorUnlockedError.clone(readOnly=False)
        assert clone != self.processorUnlockedError

        clone._uuid = self.processorUnlockedError.uuid
        clone._instantiationDatetime = self.processorUnlockedError.instantiationDatetime
        clone._lastModificationDatetime = self.processorUnlockedError.lastModificationDatetime
        assert clone == self.processorUnlockedError
        assert self.processorUnlockedError.diff(clone) == {}

        clone.targetId = 88
        assert self.processorUnlockedError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorUnlockedError(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorUnlockedError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorUnlockedError.to_dict()) == True
        assert target.checksum == self.processorUnlockedError.checksum
