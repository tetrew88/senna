"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedUpdateSystem import *

class Test_failedUpdateSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystem

            attribute:
                failedUpdateSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateSystem(self, readOnly: bool = False):
        return FailedUpdateSystem(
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
            eventType="failedUpdateSystem",
            event="failed update system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystem",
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
            self.failedUpdateSystem = self.build_failedUpdateSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateSystem.set_target_from_instance(source) == True
        assert self.failedUpdateSystem.targetId == 55
        assert self.failedUpdateSystem.targetClassUuid == source.uuid
        assert self.failedUpdateSystem.targetSystemName == source.systemName
        assert self.failedUpdateSystem.targetSystemMachine == source.systemMachine
        assert self.failedUpdateSystem.targetSystemComponentCount == 1

        assert self.failedUpdateSystem.treat() == True
        assert self.failedUpdateSystem.processed == True
        assert self.failedUpdateSystem.untreat() == True
        assert self.failedUpdateSystem.processed == False

        assert self.failedUpdateSystem.lock() == True
        assert self.failedUpdateSystem.set_target_from_instance(source) == False
        assert self.failedUpdateSystem.update({"targetId": 1}) == False
        assert self.failedUpdateSystem.unlock() == True
        assert self.failedUpdateSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateSystem
        except FailedUpdateSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemLifeCycleError):
            raise self.failedUpdateSystem
        with self.assertRaises(SystemError):
            raise self.failedUpdateSystem
        with self.assertRaises(SystemEvent):
            raise self.failedUpdateSystem
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedUpdateSystem
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedUpdateSystem
        with self.assertRaises(ClassError):
            raise self.failedUpdateSystem
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateSystem
        with self.assertRaises(Error):
            raise self.failedUpdateSystem
        with self.assertRaises(Event):
            raise self.failedUpdateSystem
        with self.assertRaises(Exception):
            raise self.failedUpdateSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateSystem.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateSystem.__init_from_json__(received.to_json())

        assert received == self.failedUpdateSystem
        assert received.checksum == self.failedUpdateSystem.checksum
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedUpdateSystem(readOnly=False)
        assert target.from_bytes(self.failedUpdateSystem.to_bytes()) == True
        assert target == self.failedUpdateSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateSystem.to_dict()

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
            alteredFailedUpdateSystem = FailedUpdateSystem(readOnly=False)
            assert alteredFailedUpdateSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateSystem.clone(readOnly=False)
        assert clone != self.failedUpdateSystem

        clone._uuid = self.failedUpdateSystem.uuid
        clone._instantiationDatetime = self.failedUpdateSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateSystem.lastModificationDatetime
        assert clone == self.failedUpdateSystem
        assert self.failedUpdateSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateSystem.to_dict()) == True
        assert target.checksum == self.failedUpdateSystem.checksum
