"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedUpdateSystemSourceName import *

class Test_failedUpdateSystemSourceName_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemSourceName

            attribute:
                failedUpdateSystemSourceName: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateSystemSourceName(self, readOnly: bool = False):
        return FailedUpdateSystemSourceName(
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
            eventType="failedUpdateSystemSourceName",
            event="failed update system source name",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemSourceName",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemSourceName",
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
            self.failedUpdateSystemSourceName = self.build_failedUpdateSystemSourceName()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateSystemSourceName.set_target_from_instance(source) == True
        assert self.failedUpdateSystemSourceName.targetId == 55
        assert self.failedUpdateSystemSourceName.targetClassUuid == source.uuid
        assert self.failedUpdateSystemSourceName.targetSystemName == source.systemName
        assert self.failedUpdateSystemSourceName.targetSystemMachine == source.systemMachine
        assert self.failedUpdateSystemSourceName.targetSystemComponentCount == 1

        assert self.failedUpdateSystemSourceName.treat() == True
        assert self.failedUpdateSystemSourceName.processed == True
        assert self.failedUpdateSystemSourceName.untreat() == True
        assert self.failedUpdateSystemSourceName.processed == False

        assert self.failedUpdateSystemSourceName.lock() == True
        assert self.failedUpdateSystemSourceName.set_target_from_instance(source) == False
        assert self.failedUpdateSystemSourceName.update({"targetId": 1}) == False
        assert self.failedUpdateSystemSourceName.unlock() == True
        assert self.failedUpdateSystemSourceName.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateSystemSourceName
        except FailedUpdateSystemSourceName as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemMetadataError):
            raise self.failedUpdateSystemSourceName
        with self.assertRaises(SystemError):
            raise self.failedUpdateSystemSourceName
        with self.assertRaises(SystemEvent):
            raise self.failedUpdateSystemSourceName
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateSystemSourceName
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateSystemSourceName
        with self.assertRaises(ClassError):
            raise self.failedUpdateSystemSourceName
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateSystemSourceName
        with self.assertRaises(Error):
            raise self.failedUpdateSystemSourceName
        with self.assertRaises(Event):
            raise self.failedUpdateSystemSourceName
        with self.assertRaises(Exception):
            raise self.failedUpdateSystemSourceName

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateSystemSourceName

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateSystemSourceName.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateSystemSourceName.__init_from_json__(received.to_json())

        assert received == self.failedUpdateSystemSourceName
        assert received.checksum == self.failedUpdateSystemSourceName.checksum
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

        target = FailedUpdateSystemSourceName(readOnly=False)
        assert target.from_bytes(self.failedUpdateSystemSourceName.to_bytes()) == True
        assert target == self.failedUpdateSystemSourceName

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateSystemSourceName.to_dict()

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
            alteredFailedUpdateSystemSourceName = FailedUpdateSystemSourceName(readOnly=False)
            assert alteredFailedUpdateSystemSourceName.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateSystemSourceName.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateSystemSourceName.clone(readOnly=False)
        assert clone != self.failedUpdateSystemSourceName

        clone._uuid = self.failedUpdateSystemSourceName.uuid
        clone._instantiationDatetime = self.failedUpdateSystemSourceName.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateSystemSourceName.lastModificationDatetime
        assert clone == self.failedUpdateSystemSourceName
        assert self.failedUpdateSystemSourceName.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateSystemSourceName.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateSystemSourceName(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateSystemSourceName.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateSystemSourceName.to_dict()) == True
        assert target.checksum == self.failedUpdateSystemSourceName.checksum
