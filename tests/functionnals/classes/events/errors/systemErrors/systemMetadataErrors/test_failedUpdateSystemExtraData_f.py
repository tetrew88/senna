"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedUpdateSystemExtraData import *

class Test_failedUpdateSystemExtraData_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemExtraData

            attribute:
                failedUpdateSystemExtraData: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateSystemExtraData(self, readOnly: bool = False):
        return FailedUpdateSystemExtraData(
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
            eventType="failedUpdateSystemExtraData",
            event="failed update system extra data",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemExtraData",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemExtraData",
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
            self.failedUpdateSystemExtraData = self.build_failedUpdateSystemExtraData()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateSystemExtraData.set_target_from_instance(source) == True
        assert self.failedUpdateSystemExtraData.targetId == 55
        assert self.failedUpdateSystemExtraData.targetClassUuid == source.uuid
        assert self.failedUpdateSystemExtraData.targetSystemName == source.systemName
        assert self.failedUpdateSystemExtraData.targetSystemMachine == source.systemMachine
        assert self.failedUpdateSystemExtraData.targetSystemComponentCount == 1

        assert self.failedUpdateSystemExtraData.treat() == True
        assert self.failedUpdateSystemExtraData.processed == True
        assert self.failedUpdateSystemExtraData.untreat() == True
        assert self.failedUpdateSystemExtraData.processed == False

        assert self.failedUpdateSystemExtraData.lock() == True
        assert self.failedUpdateSystemExtraData.set_target_from_instance(source) == False
        assert self.failedUpdateSystemExtraData.update({"targetId": 1}) == False
        assert self.failedUpdateSystemExtraData.unlock() == True
        assert self.failedUpdateSystemExtraData.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateSystemExtraData
        except FailedUpdateSystemExtraData as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemMetadataError):
            raise self.failedUpdateSystemExtraData
        with self.assertRaises(SystemError):
            raise self.failedUpdateSystemExtraData
        with self.assertRaises(SystemEvent):
            raise self.failedUpdateSystemExtraData
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateSystemExtraData
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateSystemExtraData
        with self.assertRaises(ClassError):
            raise self.failedUpdateSystemExtraData
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateSystemExtraData
        with self.assertRaises(Error):
            raise self.failedUpdateSystemExtraData
        with self.assertRaises(Event):
            raise self.failedUpdateSystemExtraData
        with self.assertRaises(Exception):
            raise self.failedUpdateSystemExtraData

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateSystemExtraData

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateSystemExtraData.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateSystemExtraData.__init_from_json__(received.to_json())

        assert received == self.failedUpdateSystemExtraData
        assert received.checksum == self.failedUpdateSystemExtraData.checksum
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

        target = FailedUpdateSystemExtraData(readOnly=False)
        assert target.from_bytes(self.failedUpdateSystemExtraData.to_bytes()) == True
        assert target == self.failedUpdateSystemExtraData

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateSystemExtraData.to_dict()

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
            alteredFailedUpdateSystemExtraData = FailedUpdateSystemExtraData(readOnly=False)
            assert alteredFailedUpdateSystemExtraData.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateSystemExtraData.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateSystemExtraData.clone(readOnly=False)
        assert clone != self.failedUpdateSystemExtraData

        clone._uuid = self.failedUpdateSystemExtraData.uuid
        clone._instantiationDatetime = self.failedUpdateSystemExtraData.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateSystemExtraData.lastModificationDatetime
        assert clone == self.failedUpdateSystemExtraData
        assert self.failedUpdateSystemExtraData.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateSystemExtraData.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateSystemExtraData(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateSystemExtraData.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateSystemExtraData.to_dict()) == True
        assert target.checksum == self.failedUpdateSystemExtraData.checksum
