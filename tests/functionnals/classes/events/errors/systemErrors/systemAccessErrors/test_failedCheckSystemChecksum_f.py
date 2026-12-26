"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.failedCheckSystemChecksum import *

class Test_failedCheckSystemChecksum_f(unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemChecksum

            attribute:
                failedCheckSystemChecksum: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCheckSystemChecksum(self, readOnly: bool = False):
        return FailedCheckSystemChecksum(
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
            eventType="failedCheckSystemChecksum",
            event="failed check system checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemChecksum",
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
            self.failedCheckSystemChecksum = self.build_failedCheckSystemChecksum()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCheckSystemChecksum.set_target_from_instance(source) == True
        assert self.failedCheckSystemChecksum.targetId == 55
        assert self.failedCheckSystemChecksum.targetClassUuid == source.uuid
        assert self.failedCheckSystemChecksum.targetSystemName == source.systemName
        assert self.failedCheckSystemChecksum.targetSystemMachine == source.systemMachine
        assert self.failedCheckSystemChecksum.targetSystemComponentCount == 1

        assert self.failedCheckSystemChecksum.treat() == True
        assert self.failedCheckSystemChecksum.processed == True
        assert self.failedCheckSystemChecksum.untreat() == True
        assert self.failedCheckSystemChecksum.processed == False

        assert self.failedCheckSystemChecksum.lock() == True
        assert self.failedCheckSystemChecksum.set_target_from_instance(source) == False
        assert self.failedCheckSystemChecksum.update({"targetId": 1}) == False
        assert self.failedCheckSystemChecksum.unlock() == True
        assert self.failedCheckSystemChecksum.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCheckSystemChecksum
        except FailedCheckSystemChecksum as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemAccessError):
            raise self.failedCheckSystemChecksum
        with self.assertRaises(SystemError):
            raise self.failedCheckSystemChecksum
        with self.assertRaises(SystemEvent):
            raise self.failedCheckSystemChecksum
        with self.assertRaises(ClassAccessError):
            raise self.failedCheckSystemChecksum
        with self.assertRaises(ClassAccessEvent):
            raise self.failedCheckSystemChecksum
        with self.assertRaises(ClassError):
            raise self.failedCheckSystemChecksum
        with self.assertRaises(ClassEvent):
            raise self.failedCheckSystemChecksum
        with self.assertRaises(Error):
            raise self.failedCheckSystemChecksum
        with self.assertRaises(Event):
            raise self.failedCheckSystemChecksum
        with self.assertRaises(Exception):
            raise self.failedCheckSystemChecksum

    def test_scenario_serialization_pipeline(self):
        received = self.failedCheckSystemChecksum

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCheckSystemChecksum.__init_from_bytes__(received.to_bytes())
                received = FailedCheckSystemChecksum.__init_from_json__(received.to_json())

        assert received == self.failedCheckSystemChecksum
        assert received.checksum == self.failedCheckSystemChecksum.checksum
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

        target = FailedCheckSystemChecksum(readOnly=False)
        assert target.from_bytes(self.failedCheckSystemChecksum.to_bytes()) == True
        assert target == self.failedCheckSystemChecksum

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCheckSystemChecksum.to_dict()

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
            alteredFailedCheckSystemChecksum = FailedCheckSystemChecksum(readOnly=False)
            assert alteredFailedCheckSystemChecksum.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCheckSystemChecksum.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCheckSystemChecksum.clone(readOnly=False)
        assert clone != self.failedCheckSystemChecksum

        clone._uuid = self.failedCheckSystemChecksum.uuid
        clone._instantiationDatetime = self.failedCheckSystemChecksum.instantiationDatetime
        clone._lastModificationDatetime = self.failedCheckSystemChecksum.lastModificationDatetime
        assert clone == self.failedCheckSystemChecksum
        assert self.failedCheckSystemChecksum.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCheckSystemChecksum.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCheckSystemChecksum(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCheckSystemChecksum.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCheckSystemChecksum.to_dict()) == True
        assert target.checksum == self.failedCheckSystemChecksum.checksum
