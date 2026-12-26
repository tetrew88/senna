"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedChangeSystemState import *

class Test_failedChangeSystemState_f(unittest.TestCase):
    """
        functional testing class of the FailedChangeSystemState

            attribute:
                failedChangeSystemState: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedChangeSystemState(self, readOnly: bool = False):
        return FailedChangeSystemState(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedChangeSystemState",
            event="failed change system state",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeSystemState",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeSystemState",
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
            self.failedChangeSystemState = self.build_failedChangeSystemState()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedChangeSystemState.set_target_from_instance(source) == True
        assert self.failedChangeSystemState.targetId == 55
        assert self.failedChangeSystemState.targetClassUuid == source.uuid
        assert self.failedChangeSystemState.targetSystemName == source.systemName
        assert self.failedChangeSystemState.targetSystemMachine == source.systemMachine
        assert self.failedChangeSystemState.targetSystemComponentCount == 1

        assert self.failedChangeSystemState.treat() == True
        assert self.failedChangeSystemState.processed == True
        assert self.failedChangeSystemState.untreat() == True
        assert self.failedChangeSystemState.processed == False

        assert self.failedChangeSystemState.lock() == True
        assert self.failedChangeSystemState.set_target_from_instance(source) == False
        assert self.failedChangeSystemState.update({"targetId": 1}) == False
        assert self.failedChangeSystemState.unlock() == True
        assert self.failedChangeSystemState.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedChangeSystemState
        except FailedChangeSystemState as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStateError):
            raise self.failedChangeSystemState
        with self.assertRaises(SystemError):
            raise self.failedChangeSystemState
        with self.assertRaises(SystemEvent):
            raise self.failedChangeSystemState
        with self.assertRaises(ClassStateError):
            raise self.failedChangeSystemState
        with self.assertRaises(ClassStateEvent):
            raise self.failedChangeSystemState
        with self.assertRaises(ClassError):
            raise self.failedChangeSystemState
        with self.assertRaises(ClassEvent):
            raise self.failedChangeSystemState
        with self.assertRaises(Error):
            raise self.failedChangeSystemState
        with self.assertRaises(Event):
            raise self.failedChangeSystemState
        with self.assertRaises(Exception):
            raise self.failedChangeSystemState

    def test_scenario_serialization_pipeline(self):
        received = self.failedChangeSystemState

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedChangeSystemState.__init_from_bytes__(received.to_bytes())
                received = FailedChangeSystemState.__init_from_json__(received.to_json())

        assert received == self.failedChangeSystemState
        assert received.checksum == self.failedChangeSystemState.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedChangeSystemState(readOnly=False)
        assert target.from_bytes(self.failedChangeSystemState.to_bytes()) == True
        assert target == self.failedChangeSystemState

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedChangeSystemState.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredFailedChangeSystemState = FailedChangeSystemState(readOnly=False)
            assert alteredFailedChangeSystemState.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedChangeSystemState.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedChangeSystemState.clone(readOnly=False)
        assert clone != self.failedChangeSystemState

        clone._uuid = self.failedChangeSystemState.uuid
        clone._instantiationDatetime = self.failedChangeSystemState.instantiationDatetime
        clone._lastModificationDatetime = self.failedChangeSystemState.lastModificationDatetime
        assert clone == self.failedChangeSystemState
        assert self.failedChangeSystemState.diff(clone) == {}

        clone.targetId = 88
        assert self.failedChangeSystemState.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedChangeSystemState(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedChangeSystemState.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedChangeSystemState.to_dict()) == True
        assert target.checksum == self.failedChangeSystemState.checksum
