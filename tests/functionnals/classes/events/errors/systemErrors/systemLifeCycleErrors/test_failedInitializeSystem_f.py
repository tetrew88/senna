"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedInitializeSystem import *

class Test_failedInitializeSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedInitializeSystem

            attribute:
                failedInitializeSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedInitializeSystem(self, readOnly: bool = False):
        return FailedInitializeSystem(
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
            eventType="failedInitializeSystem",
            event="failed initialize system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedInitializeSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedInitializeSystem",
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
            self.failedInitializeSystem = self.build_failedInitializeSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedInitializeSystem.set_target_from_instance(source) == True
        assert self.failedInitializeSystem.targetId == 55
        assert self.failedInitializeSystem.targetClassUuid == source.uuid
        assert self.failedInitializeSystem.targetSystemName == source.systemName
        assert self.failedInitializeSystem.targetSystemMachine == source.systemMachine
        assert self.failedInitializeSystem.targetSystemComponentCount == 1

        assert self.failedInitializeSystem.treat() == True
        assert self.failedInitializeSystem.processed == True
        assert self.failedInitializeSystem.untreat() == True
        assert self.failedInitializeSystem.processed == False

        assert self.failedInitializeSystem.lock() == True
        assert self.failedInitializeSystem.set_target_from_instance(source) == False
        assert self.failedInitializeSystem.update({"targetId": 1}) == False
        assert self.failedInitializeSystem.unlock() == True
        assert self.failedInitializeSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedInitializeSystem
        except FailedInitializeSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemLifeCycleError):
            raise self.failedInitializeSystem
        with self.assertRaises(SystemError):
            raise self.failedInitializeSystem
        with self.assertRaises(SystemEvent):
            raise self.failedInitializeSystem
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedInitializeSystem
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedInitializeSystem
        with self.assertRaises(ClassError):
            raise self.failedInitializeSystem
        with self.assertRaises(ClassEvent):
            raise self.failedInitializeSystem
        with self.assertRaises(Error):
            raise self.failedInitializeSystem
        with self.assertRaises(Event):
            raise self.failedInitializeSystem
        with self.assertRaises(Exception):
            raise self.failedInitializeSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedInitializeSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedInitializeSystem.__init_from_bytes__(received.to_bytes())
                received = FailedInitializeSystem.__init_from_json__(received.to_json())

        assert received == self.failedInitializeSystem
        assert received.checksum == self.failedInitializeSystem.checksum
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedInitializeSystem(readOnly=False)
        assert target.from_bytes(self.failedInitializeSystem.to_bytes()) == True
        assert target == self.failedInitializeSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedInitializeSystem.to_dict()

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
            alteredFailedInitializeSystem = FailedInitializeSystem(readOnly=False)
            assert alteredFailedInitializeSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedInitializeSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedInitializeSystem.clone(readOnly=False)
        assert clone != self.failedInitializeSystem

        clone._uuid = self.failedInitializeSystem.uuid
        clone._instantiationDatetime = self.failedInitializeSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedInitializeSystem.lastModificationDatetime
        assert clone == self.failedInitializeSystem
        assert self.failedInitializeSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedInitializeSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedInitializeSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedInitializeSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedInitializeSystem.to_dict()) == True
        assert target.checksum == self.failedInitializeSystem.checksum
