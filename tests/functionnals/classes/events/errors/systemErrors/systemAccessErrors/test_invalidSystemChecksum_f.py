"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.invalidSystemChecksum import *

class Test_invalidSystemChecksum_f(unittest.TestCase):
    """
        functional testing class of the InvalidSystemChecksum

            attribute:
                invalidSystemChecksum: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_invalidSystemChecksum(self, readOnly: bool = False):
        return InvalidSystemChecksum(
            id=1,
            expectedChecksum="aaaaaaaa",
            actualChecksum="bbbbbbbb",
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
            eventType="invalidSystemChecksum",
            event="invalid system checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="InvalidSystemChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="InvalidSystemChecksum",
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
            self.invalidSystemChecksum = self.build_invalidSystemChecksum()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.invalidSystemChecksum.set_target_from_instance(source) == True
        assert self.invalidSystemChecksum.targetId == 55
        assert self.invalidSystemChecksum.targetClassUuid == source.uuid
        assert self.invalidSystemChecksum.targetSystemName == source.systemName
        assert self.invalidSystemChecksum.targetSystemMachine == source.systemMachine
        assert self.invalidSystemChecksum.targetSystemComponentCount == 1

        assert self.invalidSystemChecksum.treat() == True
        assert self.invalidSystemChecksum.processed == True
        assert self.invalidSystemChecksum.untreat() == True
        assert self.invalidSystemChecksum.processed == False

        assert self.invalidSystemChecksum.lock() == True
        assert self.invalidSystemChecksum.set_target_from_instance(source) == False
        assert self.invalidSystemChecksum.update({"targetId": 1}) == False
        assert self.invalidSystemChecksum.unlock() == True
        assert self.invalidSystemChecksum.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.invalidSystemChecksum
        except InvalidSystemChecksum as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemAccessError):
            raise self.invalidSystemChecksum
        with self.assertRaises(SystemError):
            raise self.invalidSystemChecksum
        with self.assertRaises(SystemEvent):
            raise self.invalidSystemChecksum
        with self.assertRaises(ClassAccessError):
            raise self.invalidSystemChecksum
        with self.assertRaises(ClassAccessEvent):
            raise self.invalidSystemChecksum
        with self.assertRaises(ClassError):
            raise self.invalidSystemChecksum
        with self.assertRaises(ClassEvent):
            raise self.invalidSystemChecksum
        with self.assertRaises(Error):
            raise self.invalidSystemChecksum
        with self.assertRaises(Event):
            raise self.invalidSystemChecksum
        with self.assertRaises(Exception):
            raise self.invalidSystemChecksum

    def test_scenario_serialization_pipeline(self):
        received = self.invalidSystemChecksum

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = InvalidSystemChecksum.__init_from_bytes__(received.to_bytes())
                received = InvalidSystemChecksum.__init_from_json__(received.to_json())

        assert received == self.invalidSystemChecksum
        assert received.checksum == self.invalidSystemChecksum.checksum
        assert received.expectedChecksum == "aaaaaaaa"
        assert received.actualChecksum == "bbbbbbbb"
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

        target = InvalidSystemChecksum(readOnly=False)
        assert target.from_bytes(self.invalidSystemChecksum.to_bytes()) == True
        assert target == self.invalidSystemChecksum

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.invalidSystemChecksum.to_dict()

        for key, alteredValue in [
            ("expectedChecksum", "cccccccc"),
            ("actualChecksum", "dddddddd"),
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
            alteredInvalidSystemChecksum = InvalidSystemChecksum(readOnly=False)
            assert alteredInvalidSystemChecksum.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredInvalidSystemChecksum.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.invalidSystemChecksum.clone(readOnly=False)
        assert clone != self.invalidSystemChecksum

        clone._uuid = self.invalidSystemChecksum.uuid
        clone._instantiationDatetime = self.invalidSystemChecksum.instantiationDatetime
        clone._lastModificationDatetime = self.invalidSystemChecksum.lastModificationDatetime
        assert clone == self.invalidSystemChecksum
        assert self.invalidSystemChecksum.diff(clone) == {}

        clone.targetId = 88
        assert self.invalidSystemChecksum.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = InvalidSystemChecksum(readOnly=False)
        checksum = target.checksum
        corrupted = self.invalidSystemChecksum.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.invalidSystemChecksum.to_dict()) == True
        assert target.checksum == self.invalidSystemChecksum.checksum
