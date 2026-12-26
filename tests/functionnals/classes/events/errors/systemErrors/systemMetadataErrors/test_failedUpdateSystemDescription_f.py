"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedUpdateSystemDescription import *

class Test_failedUpdateSystemDescription_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemDescription

            attribute:
                failedUpdateSystemDescription: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateSystemDescription(self, readOnly: bool = False):
        return FailedUpdateSystemDescription(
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
            eventType="failedUpdateSystemDescription",
            event="failed update system description",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemDescription",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemDescription",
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
            self.failedUpdateSystemDescription = self.build_failedUpdateSystemDescription()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateSystemDescription.set_target_from_instance(source) == True
        assert self.failedUpdateSystemDescription.targetId == 55
        assert self.failedUpdateSystemDescription.targetClassUuid == source.uuid
        assert self.failedUpdateSystemDescription.targetSystemName == source.systemName
        assert self.failedUpdateSystemDescription.targetSystemMachine == source.systemMachine
        assert self.failedUpdateSystemDescription.targetSystemComponentCount == 1

        assert self.failedUpdateSystemDescription.treat() == True
        assert self.failedUpdateSystemDescription.processed == True
        assert self.failedUpdateSystemDescription.untreat() == True
        assert self.failedUpdateSystemDescription.processed == False

        assert self.failedUpdateSystemDescription.lock() == True
        assert self.failedUpdateSystemDescription.set_target_from_instance(source) == False
        assert self.failedUpdateSystemDescription.update({"targetId": 1}) == False
        assert self.failedUpdateSystemDescription.unlock() == True
        assert self.failedUpdateSystemDescription.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateSystemDescription
        except FailedUpdateSystemDescription as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemMetadataError):
            raise self.failedUpdateSystemDescription
        with self.assertRaises(SystemError):
            raise self.failedUpdateSystemDescription
        with self.assertRaises(SystemEvent):
            raise self.failedUpdateSystemDescription
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateSystemDescription
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateSystemDescription
        with self.assertRaises(ClassError):
            raise self.failedUpdateSystemDescription
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateSystemDescription
        with self.assertRaises(Error):
            raise self.failedUpdateSystemDescription
        with self.assertRaises(Event):
            raise self.failedUpdateSystemDescription
        with self.assertRaises(Exception):
            raise self.failedUpdateSystemDescription

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateSystemDescription

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateSystemDescription.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateSystemDescription.__init_from_json__(received.to_json())

        assert received == self.failedUpdateSystemDescription
        assert received.checksum == self.failedUpdateSystemDescription.checksum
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

        target = FailedUpdateSystemDescription(readOnly=False)
        assert target.from_bytes(self.failedUpdateSystemDescription.to_bytes()) == True
        assert target == self.failedUpdateSystemDescription

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateSystemDescription.to_dict()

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
            alteredFailedUpdateSystemDescription = FailedUpdateSystemDescription(readOnly=False)
            assert alteredFailedUpdateSystemDescription.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateSystemDescription.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateSystemDescription.clone(readOnly=False)
        assert clone != self.failedUpdateSystemDescription

        clone._uuid = self.failedUpdateSystemDescription.uuid
        clone._instantiationDatetime = self.failedUpdateSystemDescription.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateSystemDescription.lastModificationDatetime
        assert clone == self.failedUpdateSystemDescription
        assert self.failedUpdateSystemDescription.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateSystemDescription.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateSystemDescription(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateSystemDescription.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateSystemDescription.to_dict()) == True
        assert target.checksum == self.failedUpdateSystemDescription.checksum
