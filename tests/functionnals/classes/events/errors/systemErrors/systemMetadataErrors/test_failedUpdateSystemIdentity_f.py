"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedUpdateSystemIdentity import *

class Test_failedUpdateSystemIdentity_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemIdentity

            attribute:
                failedUpdateSystemIdentity: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateSystemIdentity(self, readOnly: bool = False):
        return FailedUpdateSystemIdentity(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedUpdateSystemIdentity",
            event="failed update system identity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemIdentity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemIdentity",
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
            self.failedUpdateSystemIdentity = self.build_failedUpdateSystemIdentity()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateSystemIdentity.set_target_from_instance(source) == True
        assert self.failedUpdateSystemIdentity.targetId == 55
        assert self.failedUpdateSystemIdentity.targetClassUuid == source.uuid
        assert self.failedUpdateSystemIdentity.targetSystemName == source.systemName
        assert self.failedUpdateSystemIdentity.targetSystemMachine == source.systemMachine
        assert self.failedUpdateSystemIdentity.targetSystemComponentCount == 1

        assert self.failedUpdateSystemIdentity.treat() == True
        assert self.failedUpdateSystemIdentity.processed == True
        assert self.failedUpdateSystemIdentity.untreat() == True
        assert self.failedUpdateSystemIdentity.processed == False

        assert self.failedUpdateSystemIdentity.lock() == True
        assert self.failedUpdateSystemIdentity.set_target_from_instance(source) == False
        assert self.failedUpdateSystemIdentity.update({"targetId": 1}) == False
        assert self.failedUpdateSystemIdentity.unlock() == True
        assert self.failedUpdateSystemIdentity.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateSystemIdentity
        except FailedUpdateSystemIdentity as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemMetadataError):
            raise self.failedUpdateSystemIdentity
        with self.assertRaises(SystemError):
            raise self.failedUpdateSystemIdentity
        with self.assertRaises(SystemEvent):
            raise self.failedUpdateSystemIdentity
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateSystemIdentity
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateSystemIdentity
        with self.assertRaises(ClassError):
            raise self.failedUpdateSystemIdentity
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateSystemIdentity
        with self.assertRaises(Error):
            raise self.failedUpdateSystemIdentity
        with self.assertRaises(Event):
            raise self.failedUpdateSystemIdentity
        with self.assertRaises(Exception):
            raise self.failedUpdateSystemIdentity

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateSystemIdentity

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateSystemIdentity.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateSystemIdentity.__init_from_json__(received.to_json())

        assert received == self.failedUpdateSystemIdentity
        assert received.checksum == self.failedUpdateSystemIdentity.checksum
        assert received.metadataField == "description"
        assert received.modifiedKeys == ["description"]
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedUpdateSystemIdentity(readOnly=False)
        assert target.from_bytes(self.failedUpdateSystemIdentity.to_bytes()) == True
        assert target == self.failedUpdateSystemIdentity

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateSystemIdentity.to_dict()

        for key, alteredValue in [
            ("metadataField", "tags"),
            ("modifiedKeys", ["tags"]),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredFailedUpdateSystemIdentity = FailedUpdateSystemIdentity(readOnly=False)
            assert alteredFailedUpdateSystemIdentity.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateSystemIdentity.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateSystemIdentity.clone(readOnly=False)
        assert clone != self.failedUpdateSystemIdentity

        clone._uuid = self.failedUpdateSystemIdentity.uuid
        clone._instantiationDatetime = self.failedUpdateSystemIdentity.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateSystemIdentity.lastModificationDatetime
        assert clone == self.failedUpdateSystemIdentity
        assert self.failedUpdateSystemIdentity.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateSystemIdentity.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateSystemIdentity(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateSystemIdentity.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateSystemIdentity.to_dict()) == True
        assert target.checksum == self.failedUpdateSystemIdentity.checksum
