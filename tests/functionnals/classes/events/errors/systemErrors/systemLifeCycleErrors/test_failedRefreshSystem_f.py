"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedRefreshSystem import *

class Test_failedRefreshSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedRefreshSystem

            attribute:
                failedRefreshSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedRefreshSystem(self, readOnly: bool = False):
        return FailedRefreshSystem(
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
            eventType="failedRefreshSystem",
            event="failed refresh system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRefreshSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRefreshSystem",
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
            self.failedRefreshSystem = self.build_failedRefreshSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedRefreshSystem.set_target_from_instance(source) == True
        assert self.failedRefreshSystem.targetId == 55
        assert self.failedRefreshSystem.targetClassUuid == source.uuid
        assert self.failedRefreshSystem.targetSystemName == source.systemName
        assert self.failedRefreshSystem.targetSystemMachine == source.systemMachine
        assert self.failedRefreshSystem.targetSystemComponentCount == 1

        assert self.failedRefreshSystem.treat() == True
        assert self.failedRefreshSystem.processed == True
        assert self.failedRefreshSystem.untreat() == True
        assert self.failedRefreshSystem.processed == False

        assert self.failedRefreshSystem.lock() == True
        assert self.failedRefreshSystem.set_target_from_instance(source) == False
        assert self.failedRefreshSystem.update({"targetId": 1}) == False
        assert self.failedRefreshSystem.unlock() == True
        assert self.failedRefreshSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedRefreshSystem
        except FailedRefreshSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemLifeCycleError):
            raise self.failedRefreshSystem
        with self.assertRaises(SystemError):
            raise self.failedRefreshSystem
        with self.assertRaises(SystemEvent):
            raise self.failedRefreshSystem
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedRefreshSystem
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedRefreshSystem
        with self.assertRaises(ClassError):
            raise self.failedRefreshSystem
        with self.assertRaises(ClassEvent):
            raise self.failedRefreshSystem
        with self.assertRaises(Error):
            raise self.failedRefreshSystem
        with self.assertRaises(Event):
            raise self.failedRefreshSystem
        with self.assertRaises(Exception):
            raise self.failedRefreshSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedRefreshSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedRefreshSystem.__init_from_bytes__(received.to_bytes())
                received = FailedRefreshSystem.__init_from_json__(received.to_json())

        assert received == self.failedRefreshSystem
        assert received.checksum == self.failedRefreshSystem.checksum
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedRefreshSystem(readOnly=False)
        assert target.from_bytes(self.failedRefreshSystem.to_bytes()) == True
        assert target == self.failedRefreshSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedRefreshSystem.to_dict()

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
            alteredFailedRefreshSystem = FailedRefreshSystem(readOnly=False)
            assert alteredFailedRefreshSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedRefreshSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedRefreshSystem.clone(readOnly=False)
        assert clone != self.failedRefreshSystem

        clone._uuid = self.failedRefreshSystem.uuid
        clone._instantiationDatetime = self.failedRefreshSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedRefreshSystem.lastModificationDatetime
        assert clone == self.failedRefreshSystem
        assert self.failedRefreshSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedRefreshSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedRefreshSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedRefreshSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedRefreshSystem.to_dict()) == True
        assert target.checksum == self.failedRefreshSystem.checksum
