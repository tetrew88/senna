"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.systemAccessError import *

class Test_systemAccessError_f(unittest.TestCase):
    """
        functional testing class of the SystemAccessError

            attribute:
                systemAccessError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemAccessError(self, readOnly: bool = False):
        return SystemAccessError(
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
            eventType="systemAccessError",
            event="system access error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemAccessError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemAccessError",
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
            self.systemAccessError = self.build_systemAccessError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemAccessError.set_target_from_instance(source) == True
        assert self.systemAccessError.targetId == 55
        assert self.systemAccessError.targetClassUuid == source.uuid
        assert self.systemAccessError.targetSystemName == source.systemName
        assert self.systemAccessError.targetSystemMachine == source.systemMachine
        assert self.systemAccessError.targetSystemComponentCount == 1

        assert self.systemAccessError.treat() == True
        assert self.systemAccessError.processed == True
        assert self.systemAccessError.untreat() == True
        assert self.systemAccessError.processed == False

        assert self.systemAccessError.lock() == True
        assert self.systemAccessError.set_target_from_instance(source) == False
        assert self.systemAccessError.update({"targetId": 1}) == False
        assert self.systemAccessError.unlock() == True
        assert self.systemAccessError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemAccessError
        except SystemAccessError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemError):
            raise self.systemAccessError
        with self.assertRaises(SystemEvent):
            raise self.systemAccessError
        with self.assertRaises(ClassAccessError):
            raise self.systemAccessError
        with self.assertRaises(ClassAccessEvent):
            raise self.systemAccessError
        with self.assertRaises(ClassError):
            raise self.systemAccessError
        with self.assertRaises(ClassEvent):
            raise self.systemAccessError
        with self.assertRaises(Error):
            raise self.systemAccessError
        with self.assertRaises(Event):
            raise self.systemAccessError
        with self.assertRaises(Exception):
            raise self.systemAccessError

    def test_scenario_serialization_pipeline(self):
        received = self.systemAccessError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemAccessError.__init_from_bytes__(received.to_bytes())
                received = SystemAccessError.__init_from_json__(received.to_json())

        assert received == self.systemAccessError
        assert received.checksum == self.systemAccessError.checksum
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

        target = SystemAccessError(readOnly=False)
        assert target.from_bytes(self.systemAccessError.to_bytes()) == True
        assert target == self.systemAccessError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemAccessError.to_dict()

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
            alteredSystemAccessError = SystemAccessError(readOnly=False)
            assert alteredSystemAccessError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemAccessError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemAccessError.clone(readOnly=False)
        assert clone != self.systemAccessError

        clone._uuid = self.systemAccessError.uuid
        clone._instantiationDatetime = self.systemAccessError.instantiationDatetime
        clone._lastModificationDatetime = self.systemAccessError.lastModificationDatetime
        assert clone == self.systemAccessError
        assert self.systemAccessError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemAccessError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemAccessError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemAccessError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemAccessError.to_dict()) == True
        assert target.checksum == self.systemAccessError.checksum
