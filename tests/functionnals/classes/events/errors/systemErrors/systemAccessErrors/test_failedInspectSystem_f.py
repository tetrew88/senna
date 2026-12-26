"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.failedInspectSystem import *

class Test_failedInspectSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedInspectSystem

            attribute:
                failedInspectSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedInspectSystem(self, readOnly: bool = False):
        return FailedInspectSystem(
            id=1,
            accessorName="test user",
            accessType="read",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedInspectSystem",
            event="failed inspect system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedInspectSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedInspectSystem",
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
            self.failedInspectSystem = self.build_failedInspectSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedInspectSystem.set_target_from_instance(source) == True
        assert self.failedInspectSystem.targetId == 55
        assert self.failedInspectSystem.targetClassUuid == source.uuid
        assert self.failedInspectSystem.targetSystemName == source.systemName
        assert self.failedInspectSystem.targetSystemMachine == source.systemMachine
        assert self.failedInspectSystem.targetSystemComponentCount == 1

        assert self.failedInspectSystem.treat() == True
        assert self.failedInspectSystem.processed == True
        assert self.failedInspectSystem.untreat() == True
        assert self.failedInspectSystem.processed == False

        assert self.failedInspectSystem.lock() == True
        assert self.failedInspectSystem.set_target_from_instance(source) == False
        assert self.failedInspectSystem.update({"targetId": 1}) == False
        assert self.failedInspectSystem.unlock() == True
        assert self.failedInspectSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedInspectSystem
        except FailedInspectSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemAccessError):
            raise self.failedInspectSystem
        with self.assertRaises(SystemError):
            raise self.failedInspectSystem
        with self.assertRaises(SystemEvent):
            raise self.failedInspectSystem
        with self.assertRaises(ClassAccessError):
            raise self.failedInspectSystem
        with self.assertRaises(ClassAccessEvent):
            raise self.failedInspectSystem
        with self.assertRaises(ClassError):
            raise self.failedInspectSystem
        with self.assertRaises(ClassEvent):
            raise self.failedInspectSystem
        with self.assertRaises(Error):
            raise self.failedInspectSystem
        with self.assertRaises(Event):
            raise self.failedInspectSystem
        with self.assertRaises(Exception):
            raise self.failedInspectSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedInspectSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedInspectSystem.__init_from_bytes__(received.to_bytes())
                received = FailedInspectSystem.__init_from_json__(received.to_json())

        assert received == self.failedInspectSystem
        assert received.checksum == self.failedInspectSystem.checksum
        assert received.accessorName == "test user"
        assert received.accessType == "read"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedInspectSystem(readOnly=False)
        assert target.from_bytes(self.failedInspectSystem.to_bytes()) == True
        assert target == self.failedInspectSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedInspectSystem.to_dict()

        for key, alteredValue in [
            ("accessorName", "new user"),
            ("accessType", "write"),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredFailedInspectSystem = FailedInspectSystem(readOnly=False)
            assert alteredFailedInspectSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedInspectSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedInspectSystem.clone(readOnly=False)
        assert clone != self.failedInspectSystem

        clone._uuid = self.failedInspectSystem.uuid
        clone._instantiationDatetime = self.failedInspectSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedInspectSystem.lastModificationDatetime
        assert clone == self.failedInspectSystem
        assert self.failedInspectSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedInspectSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedInspectSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedInspectSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedInspectSystem.to_dict()) == True
        assert target.checksum == self.failedInspectSystem.checksum
