"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedLockSystem import *

class Test_failedLockSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedLockSystem

            attribute:
                failedLockSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedLockSystem(self, readOnly: bool = False):
        return FailedLockSystem(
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
            eventType="failedLockSystem",
            event="failed lock system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedLockSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedLockSystem",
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
            self.failedLockSystem = self.build_failedLockSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedLockSystem.set_target_from_instance(source) == True
        assert self.failedLockSystem.targetId == 55
        assert self.failedLockSystem.targetClassUuid == source.uuid
        assert self.failedLockSystem.targetSystemName == source.systemName
        assert self.failedLockSystem.targetSystemMachine == source.systemMachine
        assert self.failedLockSystem.targetSystemComponentCount == 1

        assert self.failedLockSystem.treat() == True
        assert self.failedLockSystem.processed == True
        assert self.failedLockSystem.untreat() == True
        assert self.failedLockSystem.processed == False

        assert self.failedLockSystem.lock() == True
        assert self.failedLockSystem.set_target_from_instance(source) == False
        assert self.failedLockSystem.update({"targetId": 1}) == False
        assert self.failedLockSystem.unlock() == True
        assert self.failedLockSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedLockSystem
        except FailedLockSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStateError):
            raise self.failedLockSystem
        with self.assertRaises(SystemError):
            raise self.failedLockSystem
        with self.assertRaises(SystemEvent):
            raise self.failedLockSystem
        with self.assertRaises(ClassStateError):
            raise self.failedLockSystem
        with self.assertRaises(ClassStateEvent):
            raise self.failedLockSystem
        with self.assertRaises(ClassError):
            raise self.failedLockSystem
        with self.assertRaises(ClassEvent):
            raise self.failedLockSystem
        with self.assertRaises(Error):
            raise self.failedLockSystem
        with self.assertRaises(Event):
            raise self.failedLockSystem
        with self.assertRaises(Exception):
            raise self.failedLockSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedLockSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedLockSystem.__init_from_bytes__(received.to_bytes())
                received = FailedLockSystem.__init_from_json__(received.to_json())

        assert received == self.failedLockSystem
        assert received.checksum == self.failedLockSystem.checksum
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

        target = FailedLockSystem(readOnly=False)
        assert target.from_bytes(self.failedLockSystem.to_bytes()) == True
        assert target == self.failedLockSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedLockSystem.to_dict()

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
            alteredFailedLockSystem = FailedLockSystem(readOnly=False)
            assert alteredFailedLockSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedLockSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedLockSystem.clone(readOnly=False)
        assert clone != self.failedLockSystem

        clone._uuid = self.failedLockSystem.uuid
        clone._instantiationDatetime = self.failedLockSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedLockSystem.lastModificationDatetime
        assert clone == self.failedLockSystem
        assert self.failedLockSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedLockSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedLockSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedLockSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedLockSystem.to_dict()) == True
        assert target.checksum == self.failedLockSystem.checksum
