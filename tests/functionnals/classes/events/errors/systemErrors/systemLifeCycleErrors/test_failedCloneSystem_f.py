"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedCloneSystem import *

class Test_failedCloneSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedCloneSystem

            attribute:
                failedCloneSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCloneSystem(self, readOnly: bool = False):
        return FailedCloneSystem(
            id=1,
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedCloneSystem",
            event="failed clone system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCloneSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCloneSystem",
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
            self.failedCloneSystem = self.build_failedCloneSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCloneSystem.set_target_from_instance(source) == True
        assert self.failedCloneSystem.targetId == 55
        assert self.failedCloneSystem.targetClassUuid == source.uuid
        assert self.failedCloneSystem.targetSystemName == source.systemName
        assert self.failedCloneSystem.targetSystemMachine == source.systemMachine
        assert self.failedCloneSystem.targetSystemComponentCount == 1

        assert self.failedCloneSystem.treat() == True
        assert self.failedCloneSystem.processed == True
        assert self.failedCloneSystem.untreat() == True
        assert self.failedCloneSystem.processed == False

        assert self.failedCloneSystem.lock() == True
        assert self.failedCloneSystem.set_target_from_instance(source) == False
        assert self.failedCloneSystem.update({"targetId": 1}) == False
        assert self.failedCloneSystem.unlock() == True
        assert self.failedCloneSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCloneSystem
        except FailedCloneSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemLifeCycleError):
            raise self.failedCloneSystem
        with self.assertRaises(SystemError):
            raise self.failedCloneSystem
        with self.assertRaises(SystemEvent):
            raise self.failedCloneSystem
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedCloneSystem
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedCloneSystem
        with self.assertRaises(ClassError):
            raise self.failedCloneSystem
        with self.assertRaises(ClassEvent):
            raise self.failedCloneSystem
        with self.assertRaises(Error):
            raise self.failedCloneSystem
        with self.assertRaises(Event):
            raise self.failedCloneSystem
        with self.assertRaises(Exception):
            raise self.failedCloneSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedCloneSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCloneSystem.__init_from_bytes__(received.to_bytes())
                received = FailedCloneSystem.__init_from_json__(received.to_json())

        assert received == self.failedCloneSystem
        assert received.checksum == self.failedCloneSystem.checksum
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedCloneSystem(readOnly=False)
        assert target.from_bytes(self.failedCloneSystem.to_bytes()) == True
        assert target == self.failedCloneSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCloneSystem.to_dict()

        for key, alteredValue in [
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredFailedCloneSystem = FailedCloneSystem(readOnly=False)
            assert alteredFailedCloneSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCloneSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCloneSystem.clone(readOnly=False)
        assert clone != self.failedCloneSystem

        clone._uuid = self.failedCloneSystem.uuid
        clone._instantiationDatetime = self.failedCloneSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedCloneSystem.lastModificationDatetime
        assert clone == self.failedCloneSystem
        assert self.failedCloneSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCloneSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCloneSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCloneSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCloneSystem.to_dict()) == True
        assert target.checksum == self.failedCloneSystem.checksum
