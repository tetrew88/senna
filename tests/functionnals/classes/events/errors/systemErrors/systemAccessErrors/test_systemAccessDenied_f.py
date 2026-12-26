"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.systemAccessDenied import *

class Test_systemAccessDenied_f(unittest.TestCase):
    """
        functional testing class of the SystemAccessDenied

            attribute:
                systemAccessDenied: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemAccessDenied(self, readOnly: bool = False):
        return SystemAccessDenied(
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
            eventType="systemAccessDenied",
            event="system access denied",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemAccessDenied",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemAccessDenied",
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
            self.systemAccessDenied = self.build_systemAccessDenied()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemAccessDenied.set_target_from_instance(source) == True
        assert self.systemAccessDenied.targetId == 55
        assert self.systemAccessDenied.targetClassUuid == source.uuid
        assert self.systemAccessDenied.targetSystemName == source.systemName
        assert self.systemAccessDenied.targetSystemMachine == source.systemMachine
        assert self.systemAccessDenied.targetSystemComponentCount == 1

        assert self.systemAccessDenied.treat() == True
        assert self.systemAccessDenied.processed == True
        assert self.systemAccessDenied.untreat() == True
        assert self.systemAccessDenied.processed == False

        assert self.systemAccessDenied.lock() == True
        assert self.systemAccessDenied.set_target_from_instance(source) == False
        assert self.systemAccessDenied.update({"targetId": 1}) == False
        assert self.systemAccessDenied.unlock() == True
        assert self.systemAccessDenied.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemAccessDenied
        except SystemAccessDenied as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemAccessError):
            raise self.systemAccessDenied
        with self.assertRaises(SystemError):
            raise self.systemAccessDenied
        with self.assertRaises(SystemEvent):
            raise self.systemAccessDenied
        with self.assertRaises(ClassAccessError):
            raise self.systemAccessDenied
        with self.assertRaises(ClassAccessEvent):
            raise self.systemAccessDenied
        with self.assertRaises(ClassError):
            raise self.systemAccessDenied
        with self.assertRaises(ClassEvent):
            raise self.systemAccessDenied
        with self.assertRaises(Error):
            raise self.systemAccessDenied
        with self.assertRaises(Event):
            raise self.systemAccessDenied
        with self.assertRaises(Exception):
            raise self.systemAccessDenied

    def test_scenario_serialization_pipeline(self):
        received = self.systemAccessDenied

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemAccessDenied.__init_from_bytes__(received.to_bytes())
                received = SystemAccessDenied.__init_from_json__(received.to_json())

        assert received == self.systemAccessDenied
        assert received.checksum == self.systemAccessDenied.checksum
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

        target = SystemAccessDenied(readOnly=False)
        assert target.from_bytes(self.systemAccessDenied.to_bytes()) == True
        assert target == self.systemAccessDenied

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemAccessDenied.to_dict()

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
            alteredSystemAccessDenied = SystemAccessDenied(readOnly=False)
            assert alteredSystemAccessDenied.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemAccessDenied.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemAccessDenied.clone(readOnly=False)
        assert clone != self.systemAccessDenied

        clone._uuid = self.systemAccessDenied.uuid
        clone._instantiationDatetime = self.systemAccessDenied.instantiationDatetime
        clone._lastModificationDatetime = self.systemAccessDenied.lastModificationDatetime
        assert clone == self.systemAccessDenied
        assert self.systemAccessDenied.diff(clone) == {}

        clone.targetId = 88
        assert self.systemAccessDenied.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemAccessDenied(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemAccessDenied.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemAccessDenied.to_dict()) == True
        assert target.checksum == self.systemAccessDenied.checksum
