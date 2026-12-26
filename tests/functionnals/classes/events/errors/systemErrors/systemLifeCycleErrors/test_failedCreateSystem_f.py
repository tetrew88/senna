"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedCreateSystem import *

class Test_failedCreateSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedCreateSystem

            attribute:
                failedCreateSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCreateSystem(self, readOnly: bool = False):
        return FailedCreateSystem(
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
            eventType="failedCreateSystem",
            event="failed create system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCreateSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCreateSystem",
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
            self.failedCreateSystem = self.build_failedCreateSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCreateSystem.set_target_from_instance(source) == True
        assert self.failedCreateSystem.targetId == 55
        assert self.failedCreateSystem.targetClassUuid == source.uuid
        assert self.failedCreateSystem.targetSystemName == source.systemName
        assert self.failedCreateSystem.targetSystemMachine == source.systemMachine
        assert self.failedCreateSystem.targetSystemComponentCount == 1

        assert self.failedCreateSystem.treat() == True
        assert self.failedCreateSystem.processed == True
        assert self.failedCreateSystem.untreat() == True
        assert self.failedCreateSystem.processed == False

        assert self.failedCreateSystem.lock() == True
        assert self.failedCreateSystem.set_target_from_instance(source) == False
        assert self.failedCreateSystem.update({"targetId": 1}) == False
        assert self.failedCreateSystem.unlock() == True
        assert self.failedCreateSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCreateSystem
        except FailedCreateSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemLifeCycleError):
            raise self.failedCreateSystem
        with self.assertRaises(SystemError):
            raise self.failedCreateSystem
        with self.assertRaises(SystemEvent):
            raise self.failedCreateSystem
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedCreateSystem
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedCreateSystem
        with self.assertRaises(ClassError):
            raise self.failedCreateSystem
        with self.assertRaises(ClassEvent):
            raise self.failedCreateSystem
        with self.assertRaises(Error):
            raise self.failedCreateSystem
        with self.assertRaises(Event):
            raise self.failedCreateSystem
        with self.assertRaises(Exception):
            raise self.failedCreateSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedCreateSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCreateSystem.__init_from_bytes__(received.to_bytes())
                received = FailedCreateSystem.__init_from_json__(received.to_json())

        assert received == self.failedCreateSystem
        assert received.checksum == self.failedCreateSystem.checksum
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedCreateSystem(readOnly=False)
        assert target.from_bytes(self.failedCreateSystem.to_bytes()) == True
        assert target == self.failedCreateSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCreateSystem.to_dict()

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
            alteredFailedCreateSystem = FailedCreateSystem(readOnly=False)
            assert alteredFailedCreateSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCreateSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCreateSystem.clone(readOnly=False)
        assert clone != self.failedCreateSystem

        clone._uuid = self.failedCreateSystem.uuid
        clone._instantiationDatetime = self.failedCreateSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedCreateSystem.lastModificationDatetime
        assert clone == self.failedCreateSystem
        assert self.failedCreateSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCreateSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCreateSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCreateSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCreateSystem.to_dict()) == True
        assert target.checksum == self.failedCreateSystem.checksum
