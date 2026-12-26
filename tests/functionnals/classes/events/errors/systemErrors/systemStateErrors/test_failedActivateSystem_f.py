"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedActivateSystem import *

class Test_failedActivateSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedActivateSystem

            attribute:
                failedActivateSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedActivateSystem(self, readOnly: bool = False):
        return FailedActivateSystem(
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
            eventType="failedActivateSystem",
            event="failed activate system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedActivateSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedActivateSystem",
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
            self.failedActivateSystem = self.build_failedActivateSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedActivateSystem.set_target_from_instance(source) == True
        assert self.failedActivateSystem.targetId == 55
        assert self.failedActivateSystem.targetClassUuid == source.uuid
        assert self.failedActivateSystem.targetSystemName == source.systemName
        assert self.failedActivateSystem.targetSystemMachine == source.systemMachine
        assert self.failedActivateSystem.targetSystemComponentCount == 1

        assert self.failedActivateSystem.treat() == True
        assert self.failedActivateSystem.processed == True
        assert self.failedActivateSystem.untreat() == True
        assert self.failedActivateSystem.processed == False

        assert self.failedActivateSystem.lock() == True
        assert self.failedActivateSystem.set_target_from_instance(source) == False
        assert self.failedActivateSystem.update({"targetId": 1}) == False
        assert self.failedActivateSystem.unlock() == True
        assert self.failedActivateSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedActivateSystem
        except FailedActivateSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStateError):
            raise self.failedActivateSystem
        with self.assertRaises(SystemError):
            raise self.failedActivateSystem
        with self.assertRaises(SystemEvent):
            raise self.failedActivateSystem
        with self.assertRaises(ClassStateError):
            raise self.failedActivateSystem
        with self.assertRaises(ClassStateEvent):
            raise self.failedActivateSystem
        with self.assertRaises(ClassError):
            raise self.failedActivateSystem
        with self.assertRaises(ClassEvent):
            raise self.failedActivateSystem
        with self.assertRaises(Error):
            raise self.failedActivateSystem
        with self.assertRaises(Event):
            raise self.failedActivateSystem
        with self.assertRaises(Exception):
            raise self.failedActivateSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedActivateSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedActivateSystem.__init_from_bytes__(received.to_bytes())
                received = FailedActivateSystem.__init_from_json__(received.to_json())

        assert received == self.failedActivateSystem
        assert received.checksum == self.failedActivateSystem.checksum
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

        target = FailedActivateSystem(readOnly=False)
        assert target.from_bytes(self.failedActivateSystem.to_bytes()) == True
        assert target == self.failedActivateSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedActivateSystem.to_dict()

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
            alteredFailedActivateSystem = FailedActivateSystem(readOnly=False)
            assert alteredFailedActivateSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedActivateSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedActivateSystem.clone(readOnly=False)
        assert clone != self.failedActivateSystem

        clone._uuid = self.failedActivateSystem.uuid
        clone._instantiationDatetime = self.failedActivateSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedActivateSystem.lastModificationDatetime
        assert clone == self.failedActivateSystem
        assert self.failedActivateSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedActivateSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedActivateSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedActivateSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedActivateSystem.to_dict()) == True
        assert target.checksum == self.failedActivateSystem.checksum
