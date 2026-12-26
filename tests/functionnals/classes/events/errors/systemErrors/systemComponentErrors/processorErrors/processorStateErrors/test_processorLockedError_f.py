"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorLockedError import *

class Test_processorLockedError_f(unittest.TestCase):
    """
        functional testing class of the ProcessorLockedError

            attribute:
                processorLockedError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorLockedError(self, readOnly: bool = False):
        return ProcessorLockedError(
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
            eventType="processorLockedError",
            event="processor locked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorLockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorLockedError",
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
            self.processorLockedError = self.build_processorLockedError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorLockedError.set_target_from_instance(source) == True
        assert self.processorLockedError.targetId == 55
        assert self.processorLockedError.targetClassUuid == source.uuid
        assert self.processorLockedError.targetComponentName == source.componentName
        assert self.processorLockedError.targetComponentType == source.componentType
        assert self.processorLockedError.targetSystemId == source.systemId
        assert self.processorLockedError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorLockedError.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorLockedError.treat() == True
        assert self.processorLockedError.processed == True
        assert self.processorLockedError.untreat() == True
        assert self.processorLockedError.processed == False

        assert self.processorLockedError.lock() == True
        assert self.processorLockedError.set_target_from_instance(source) == False
        assert self.processorLockedError.update({"targetId": 1}) == False
        assert self.processorLockedError.unlock() == True
        assert self.processorLockedError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorLockedError
        except ProcessorLockedError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStateError):
            raise self.processorLockedError
        with self.assertRaises(ProcessorError):
            raise self.processorLockedError
        with self.assertRaises(ProcessorEvent):
            raise self.processorLockedError
        with self.assertRaises(SystemComponentLockedError):
            raise self.processorLockedError
        with self.assertRaises(SystemComponentStateError):
            raise self.processorLockedError
        with self.assertRaises(SystemComponentError):
            raise self.processorLockedError
        with self.assertRaises(SystemComponentEvent):
            raise self.processorLockedError
        with self.assertRaises(ClassStateError):
            raise self.processorLockedError
        with self.assertRaises(ClassStateEvent):
            raise self.processorLockedError
        with self.assertRaises(ClassError):
            raise self.processorLockedError
        with self.assertRaises(ClassEvent):
            raise self.processorLockedError
        with self.assertRaises(Error):
            raise self.processorLockedError
        with self.assertRaises(Event):
            raise self.processorLockedError
        with self.assertRaises(Exception):
            raise self.processorLockedError

    def test_scenario_serialization_pipeline(self):
        received = self.processorLockedError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorLockedError.__init_from_bytes__(received.to_bytes())
                received = ProcessorLockedError.__init_from_json__(received.to_json())

        assert received == self.processorLockedError
        assert received.checksum == self.processorLockedError.checksum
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

        target = ProcessorLockedError(readOnly=False)
        assert target.from_bytes(self.processorLockedError.to_bytes()) == True
        assert target == self.processorLockedError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorLockedError.to_dict()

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
            alteredProcessorLockedError = ProcessorLockedError(readOnly=False)
            assert alteredProcessorLockedError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorLockedError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorLockedError.clone(readOnly=False)
        assert clone != self.processorLockedError

        clone._uuid = self.processorLockedError.uuid
        clone._instantiationDatetime = self.processorLockedError.instantiationDatetime
        clone._lastModificationDatetime = self.processorLockedError.lastModificationDatetime
        assert clone == self.processorLockedError
        assert self.processorLockedError.diff(clone) == {}

        clone.targetId = 88
        assert self.processorLockedError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorLockedError(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorLockedError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorLockedError.to_dict()) == True
        assert target.checksum == self.processorLockedError.checksum
