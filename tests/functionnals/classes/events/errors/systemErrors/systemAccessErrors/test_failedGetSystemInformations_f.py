"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.failedGetSystemInformations import *

class Test_failedGetSystemInformations_f(unittest.TestCase):
    """
        functional testing class of the FailedGetSystemInformations

            attribute:
                failedGetSystemInformations: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedGetSystemInformations(self, readOnly: bool = False):
        return FailedGetSystemInformations(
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
            eventType="failedGetSystemInformations",
            event="failed get system informations",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedGetSystemInformations",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedGetSystemInformations",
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
            self.failedGetSystemInformations = self.build_failedGetSystemInformations()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedGetSystemInformations.set_target_from_instance(source) == True
        assert self.failedGetSystemInformations.targetId == 55
        assert self.failedGetSystemInformations.targetClassUuid == source.uuid
        assert self.failedGetSystemInformations.targetSystemName == source.systemName
        assert self.failedGetSystemInformations.targetSystemMachine == source.systemMachine
        assert self.failedGetSystemInformations.targetSystemComponentCount == 1

        assert self.failedGetSystemInformations.treat() == True
        assert self.failedGetSystemInformations.processed == True
        assert self.failedGetSystemInformations.untreat() == True
        assert self.failedGetSystemInformations.processed == False

        assert self.failedGetSystemInformations.lock() == True
        assert self.failedGetSystemInformations.set_target_from_instance(source) == False
        assert self.failedGetSystemInformations.update({"targetId": 1}) == False
        assert self.failedGetSystemInformations.unlock() == True
        assert self.failedGetSystemInformations.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedGetSystemInformations
        except FailedGetSystemInformations as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemAccessError):
            raise self.failedGetSystemInformations
        with self.assertRaises(SystemError):
            raise self.failedGetSystemInformations
        with self.assertRaises(SystemEvent):
            raise self.failedGetSystemInformations
        with self.assertRaises(ClassAccessError):
            raise self.failedGetSystemInformations
        with self.assertRaises(ClassAccessEvent):
            raise self.failedGetSystemInformations
        with self.assertRaises(ClassError):
            raise self.failedGetSystemInformations
        with self.assertRaises(ClassEvent):
            raise self.failedGetSystemInformations
        with self.assertRaises(Error):
            raise self.failedGetSystemInformations
        with self.assertRaises(Event):
            raise self.failedGetSystemInformations
        with self.assertRaises(Exception):
            raise self.failedGetSystemInformations

    def test_scenario_serialization_pipeline(self):
        received = self.failedGetSystemInformations

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedGetSystemInformations.__init_from_bytes__(received.to_bytes())
                received = FailedGetSystemInformations.__init_from_json__(received.to_json())

        assert received == self.failedGetSystemInformations
        assert received.checksum == self.failedGetSystemInformations.checksum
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

        target = FailedGetSystemInformations(readOnly=False)
        assert target.from_bytes(self.failedGetSystemInformations.to_bytes()) == True
        assert target == self.failedGetSystemInformations

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedGetSystemInformations.to_dict()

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
            alteredFailedGetSystemInformations = FailedGetSystemInformations(readOnly=False)
            assert alteredFailedGetSystemInformations.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedGetSystemInformations.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedGetSystemInformations.clone(readOnly=False)
        assert clone != self.failedGetSystemInformations

        clone._uuid = self.failedGetSystemInformations.uuid
        clone._instantiationDatetime = self.failedGetSystemInformations.instantiationDatetime
        clone._lastModificationDatetime = self.failedGetSystemInformations.lastModificationDatetime
        assert clone == self.failedGetSystemInformations
        assert self.failedGetSystemInformations.diff(clone) == {}

        clone.targetId = 88
        assert self.failedGetSystemInformations.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedGetSystemInformations(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedGetSystemInformations.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedGetSystemInformations.to_dict()) == True
        assert target.checksum == self.failedGetSystemInformations.checksum
