"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedChangeProcessorState import *

class Test_failedChangeProcessorState_f(unittest.TestCase):
    """
        functional testing class of the FailedChangeProcessorState

            attribute:
                failedChangeProcessorState: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedChangeProcessorState(self, readOnly: bool = False):
        return FailedChangeProcessorState(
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
            eventType="failedChangeProcessorState",
            event="failed change processor state",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeProcessorState",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeProcessorState",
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
            self.failedChangeProcessorState = self.build_failedChangeProcessorState()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedChangeProcessorState.set_target_from_instance(source) == True
        assert self.failedChangeProcessorState.targetId == 55
        assert self.failedChangeProcessorState.targetClassUuid == source.uuid
        assert self.failedChangeProcessorState.targetComponentName == source.componentName
        assert self.failedChangeProcessorState.targetComponentType == source.componentType
        assert self.failedChangeProcessorState.targetSystemId == source.systemId
        assert self.failedChangeProcessorState.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedChangeProcessorState.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedChangeProcessorState.treat() == True
        assert self.failedChangeProcessorState.processed == True
        assert self.failedChangeProcessorState.untreat() == True
        assert self.failedChangeProcessorState.processed == False

        assert self.failedChangeProcessorState.lock() == True
        assert self.failedChangeProcessorState.set_target_from_instance(source) == False
        assert self.failedChangeProcessorState.update({"targetId": 1}) == False
        assert self.failedChangeProcessorState.unlock() == True
        assert self.failedChangeProcessorState.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedChangeProcessorState
        except FailedChangeProcessorState as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStateError):
            raise self.failedChangeProcessorState
        with self.assertRaises(ProcessorError):
            raise self.failedChangeProcessorState
        with self.assertRaises(ProcessorEvent):
            raise self.failedChangeProcessorState
        with self.assertRaises(FailedChangeSystemComponentState):
            raise self.failedChangeProcessorState
        with self.assertRaises(SystemComponentStateError):
            raise self.failedChangeProcessorState
        with self.assertRaises(SystemComponentError):
            raise self.failedChangeProcessorState
        with self.assertRaises(SystemComponentEvent):
            raise self.failedChangeProcessorState
        with self.assertRaises(ClassStateError):
            raise self.failedChangeProcessorState
        with self.assertRaises(ClassStateEvent):
            raise self.failedChangeProcessorState
        with self.assertRaises(ClassError):
            raise self.failedChangeProcessorState
        with self.assertRaises(ClassEvent):
            raise self.failedChangeProcessorState
        with self.assertRaises(Error):
            raise self.failedChangeProcessorState
        with self.assertRaises(Event):
            raise self.failedChangeProcessorState
        with self.assertRaises(Exception):
            raise self.failedChangeProcessorState

    def test_scenario_serialization_pipeline(self):
        received = self.failedChangeProcessorState

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedChangeProcessorState.__init_from_bytes__(received.to_bytes())
                received = FailedChangeProcessorState.__init_from_json__(received.to_json())

        assert received == self.failedChangeProcessorState
        assert received.checksum == self.failedChangeProcessorState.checksum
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

        target = FailedChangeProcessorState(readOnly=False)
        assert target.from_bytes(self.failedChangeProcessorState.to_bytes()) == True
        assert target == self.failedChangeProcessorState

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedChangeProcessorState.to_dict()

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
            alteredFailedChangeProcessorState = FailedChangeProcessorState(readOnly=False)
            assert alteredFailedChangeProcessorState.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedChangeProcessorState.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedChangeProcessorState.clone(readOnly=False)
        assert clone != self.failedChangeProcessorState

        clone._uuid = self.failedChangeProcessorState.uuid
        clone._instantiationDatetime = self.failedChangeProcessorState.instantiationDatetime
        clone._lastModificationDatetime = self.failedChangeProcessorState.lastModificationDatetime
        assert clone == self.failedChangeProcessorState
        assert self.failedChangeProcessorState.diff(clone) == {}

        clone.targetId = 88
        assert self.failedChangeProcessorState.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedChangeProcessorState(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedChangeProcessorState.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedChangeProcessorState.to_dict()) == True
        assert target.checksum == self.failedChangeProcessorState.checksum
