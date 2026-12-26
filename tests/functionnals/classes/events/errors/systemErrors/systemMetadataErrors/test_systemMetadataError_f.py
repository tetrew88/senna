"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.systemMetadataError import *

class Test_systemMetadataError_f(unittest.TestCase):
    """
        functional testing class of the SystemMetadataError

            attribute:
                systemMetadataError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemMetadataError(self, readOnly: bool = False):
        return SystemMetadataError(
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
            eventType="systemMetadataError",
            event="system metadata error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemMetadataError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemMetadataError",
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
            self.systemMetadataError = self.build_systemMetadataError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemMetadataError.set_target_from_instance(source) == True
        assert self.systemMetadataError.targetId == 55
        assert self.systemMetadataError.targetClassUuid == source.uuid
        assert self.systemMetadataError.targetSystemName == source.systemName
        assert self.systemMetadataError.targetSystemMachine == source.systemMachine
        assert self.systemMetadataError.targetSystemComponentCount == 1

        assert self.systemMetadataError.treat() == True
        assert self.systemMetadataError.processed == True
        assert self.systemMetadataError.untreat() == True
        assert self.systemMetadataError.processed == False

        assert self.systemMetadataError.lock() == True
        assert self.systemMetadataError.set_target_from_instance(source) == False
        assert self.systemMetadataError.update({"targetId": 1}) == False
        assert self.systemMetadataError.unlock() == True
        assert self.systemMetadataError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemMetadataError
        except SystemMetadataError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemError):
            raise self.systemMetadataError
        with self.assertRaises(SystemEvent):
            raise self.systemMetadataError
        with self.assertRaises(ClassMetadataError):
            raise self.systemMetadataError
        with self.assertRaises(ClassMetadataEvent):
            raise self.systemMetadataError
        with self.assertRaises(ClassError):
            raise self.systemMetadataError
        with self.assertRaises(ClassEvent):
            raise self.systemMetadataError
        with self.assertRaises(Error):
            raise self.systemMetadataError
        with self.assertRaises(Event):
            raise self.systemMetadataError
        with self.assertRaises(Exception):
            raise self.systemMetadataError

    def test_scenario_serialization_pipeline(self):
        received = self.systemMetadataError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemMetadataError.__init_from_bytes__(received.to_bytes())
                received = SystemMetadataError.__init_from_json__(received.to_json())

        assert received == self.systemMetadataError
        assert received.checksum == self.systemMetadataError.checksum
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

        target = SystemMetadataError(readOnly=False)
        assert target.from_bytes(self.systemMetadataError.to_bytes()) == True
        assert target == self.systemMetadataError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemMetadataError.to_dict()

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
            alteredSystemMetadataError = SystemMetadataError(readOnly=False)
            assert alteredSystemMetadataError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemMetadataError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemMetadataError.clone(readOnly=False)
        assert clone != self.systemMetadataError

        clone._uuid = self.systemMetadataError.uuid
        clone._instantiationDatetime = self.systemMetadataError.instantiationDatetime
        clone._lastModificationDatetime = self.systemMetadataError.lastModificationDatetime
        assert clone == self.systemMetadataError
        assert self.systemMetadataError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemMetadataError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemMetadataError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemMetadataError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemMetadataError.to_dict()) == True
        assert target.checksum == self.systemMetadataError.checksum
