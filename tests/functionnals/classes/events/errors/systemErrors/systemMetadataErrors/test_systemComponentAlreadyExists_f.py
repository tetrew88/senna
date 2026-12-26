"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.systemComponentAlreadyExists import *

class Test_systemComponentAlreadyExists_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentAlreadyExists

            attribute:
                systemComponentAlreadyExists: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentAlreadyExists(self, readOnly: bool = False):
        return SystemComponentAlreadyExists(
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
            eventType="systemComponentAlreadyExists",
            event="system component already exists",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentAlreadyExists",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentAlreadyExists",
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
            self.systemComponentAlreadyExists = self.build_systemComponentAlreadyExists()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentAlreadyExists.set_target_from_instance(source) == True
        assert self.systemComponentAlreadyExists.targetId == 55
        assert self.systemComponentAlreadyExists.targetClassUuid == source.uuid
        assert self.systemComponentAlreadyExists.targetSystemName == source.systemName
        assert self.systemComponentAlreadyExists.targetSystemMachine == source.systemMachine
        assert self.systemComponentAlreadyExists.targetSystemComponentCount == 1

        assert self.systemComponentAlreadyExists.treat() == True
        assert self.systemComponentAlreadyExists.processed == True
        assert self.systemComponentAlreadyExists.untreat() == True
        assert self.systemComponentAlreadyExists.processed == False

        assert self.systemComponentAlreadyExists.lock() == True
        assert self.systemComponentAlreadyExists.set_target_from_instance(source) == False
        assert self.systemComponentAlreadyExists.update({"targetId": 1}) == False
        assert self.systemComponentAlreadyExists.unlock() == True
        assert self.systemComponentAlreadyExists.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentAlreadyExists
        except SystemComponentAlreadyExists as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemMetadataError):
            raise self.systemComponentAlreadyExists
        with self.assertRaises(SystemError):
            raise self.systemComponentAlreadyExists
        with self.assertRaises(SystemEvent):
            raise self.systemComponentAlreadyExists
        with self.assertRaises(ClassMetadataError):
            raise self.systemComponentAlreadyExists
        with self.assertRaises(ClassMetadataEvent):
            raise self.systemComponentAlreadyExists
        with self.assertRaises(ClassError):
            raise self.systemComponentAlreadyExists
        with self.assertRaises(ClassEvent):
            raise self.systemComponentAlreadyExists
        with self.assertRaises(Error):
            raise self.systemComponentAlreadyExists
        with self.assertRaises(Event):
            raise self.systemComponentAlreadyExists
        with self.assertRaises(Exception):
            raise self.systemComponentAlreadyExists

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentAlreadyExists

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentAlreadyExists.__init_from_bytes__(received.to_bytes())
                received = SystemComponentAlreadyExists.__init_from_json__(received.to_json())

        assert received == self.systemComponentAlreadyExists
        assert received.checksum == self.systemComponentAlreadyExists.checksum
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

        target = SystemComponentAlreadyExists(readOnly=False)
        assert target.from_bytes(self.systemComponentAlreadyExists.to_bytes()) == True
        assert target == self.systemComponentAlreadyExists

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentAlreadyExists.to_dict()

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
            alteredSystemComponentAlreadyExists = SystemComponentAlreadyExists(readOnly=False)
            assert alteredSystemComponentAlreadyExists.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentAlreadyExists.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentAlreadyExists.clone(readOnly=False)
        assert clone != self.systemComponentAlreadyExists

        clone._uuid = self.systemComponentAlreadyExists.uuid
        clone._instantiationDatetime = self.systemComponentAlreadyExists.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentAlreadyExists.lastModificationDatetime
        assert clone == self.systemComponentAlreadyExists
        assert self.systemComponentAlreadyExists.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentAlreadyExists.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentAlreadyExists(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentAlreadyExists.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentAlreadyExists.to_dict()) == True
        assert target.checksum == self.systemComponentAlreadyExists.checksum
