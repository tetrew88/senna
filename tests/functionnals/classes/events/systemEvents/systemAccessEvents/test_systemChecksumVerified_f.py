"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemAccessEvents.systemChecksumVerified import *

class Test_systemChecksumVerified_f(unittest.TestCase):
    """
        functional testing class of the SystemChecksumVerified

            attribute:
                systemChecksumVerified: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemChecksumVerified(self, readOnly: bool = False):
        return SystemChecksumVerified(
            id=1,
            isValid=False,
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
            eventType="systemChecksumVerified",
            event="system checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemChecksumVerified",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemChecksumVerified",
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
            self.systemChecksumVerified = self.build_systemChecksumVerified()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemChecksumVerified.set_target_from_instance(source) == True
        assert self.systemChecksumVerified.targetId == 55
        assert self.systemChecksumVerified.targetClassUuid == source.uuid
        assert self.systemChecksumVerified.targetSystemName == source.systemName
        assert self.systemChecksumVerified.targetSystemMachine == source.systemMachine
        assert self.systemChecksumVerified.targetSystemComponentCount == 1

        assert self.systemChecksumVerified.treat() == True
        assert self.systemChecksumVerified.processed == True
        assert self.systemChecksumVerified.untreat() == True
        assert self.systemChecksumVerified.processed == False

        assert self.systemChecksumVerified.lock() == True
        assert self.systemChecksumVerified.set_target_from_instance(source) == False
        assert self.systemChecksumVerified.update({"targetId": 1}) == False
        assert self.systemChecksumVerified.unlock() == True
        assert self.systemChecksumVerified.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemChecksumVerified
        except SystemChecksumVerified as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemAccessEvent):
            raise self.systemChecksumVerified
        with self.assertRaises(SystemEvent):
            raise self.systemChecksumVerified
        with self.assertRaises(ClassAccessEvent):
            raise self.systemChecksumVerified
        with self.assertRaises(ClassEvent):
            raise self.systemChecksumVerified
        with self.assertRaises(Event):
            raise self.systemChecksumVerified
        with self.assertRaises(Exception):
            raise self.systemChecksumVerified

    def test_scenario_serialization_pipeline(self):
        received = self.systemChecksumVerified

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemChecksumVerified.__init_from_bytes__(received.to_bytes())
                received = SystemChecksumVerified.__init_from_json__(received.to_json())

        assert received == self.systemChecksumVerified
        assert received.checksum == self.systemChecksumVerified.checksum
        assert received.isValid == False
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

        target = SystemChecksumVerified(readOnly=False)
        assert target.from_bytes(self.systemChecksumVerified.to_bytes()) == True
        assert target == self.systemChecksumVerified

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemChecksumVerified.to_dict()

        for key, alteredValue in [
            ("isValid", True),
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
            alteredSystemChecksumVerified = SystemChecksumVerified(readOnly=False)
            assert alteredSystemChecksumVerified.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemChecksumVerified.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemChecksumVerified.clone(readOnly=False)
        assert clone != self.systemChecksumVerified

        clone._uuid = self.systemChecksumVerified.uuid
        clone._instantiationDatetime = self.systemChecksumVerified.instantiationDatetime
        clone._lastModificationDatetime = self.systemChecksumVerified.lastModificationDatetime
        assert clone == self.systemChecksumVerified
        assert self.systemChecksumVerified.diff(clone) == {}

        clone.targetId = 88
        assert self.systemChecksumVerified.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemChecksumVerified(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemChecksumVerified.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemChecksumVerified.to_dict()) == True
        assert target.checksum == self.systemChecksumVerified.checksum
