"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.systemComponentNotFound import *

class Test_systemComponentNotFound_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentNotFound

            attribute:
                systemComponentNotFound: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentNotFound(self, readOnly: bool = False):
        return SystemComponentNotFound(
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
            eventType="systemComponentNotFound",
            event="system component not found",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentNotFound",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentNotFound",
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
            self.systemComponentNotFound = self.build_systemComponentNotFound()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentNotFound.set_target_from_instance(source) == True
        assert self.systemComponentNotFound.targetId == 55
        assert self.systemComponentNotFound.targetClassUuid == source.uuid
        assert self.systemComponentNotFound.targetSystemName == source.systemName
        assert self.systemComponentNotFound.targetSystemMachine == source.systemMachine
        assert self.systemComponentNotFound.targetSystemComponentCount == 1

        assert self.systemComponentNotFound.treat() == True
        assert self.systemComponentNotFound.processed == True
        assert self.systemComponentNotFound.untreat() == True
        assert self.systemComponentNotFound.processed == False

        assert self.systemComponentNotFound.lock() == True
        assert self.systemComponentNotFound.set_target_from_instance(source) == False
        assert self.systemComponentNotFound.update({"targetId": 1}) == False
        assert self.systemComponentNotFound.unlock() == True
        assert self.systemComponentNotFound.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentNotFound
        except SystemComponentNotFound as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemMetadataError):
            raise self.systemComponentNotFound
        with self.assertRaises(SystemError):
            raise self.systemComponentNotFound
        with self.assertRaises(SystemEvent):
            raise self.systemComponentNotFound
        with self.assertRaises(ClassMetadataError):
            raise self.systemComponentNotFound
        with self.assertRaises(ClassMetadataEvent):
            raise self.systemComponentNotFound
        with self.assertRaises(ClassError):
            raise self.systemComponentNotFound
        with self.assertRaises(ClassEvent):
            raise self.systemComponentNotFound
        with self.assertRaises(Error):
            raise self.systemComponentNotFound
        with self.assertRaises(Event):
            raise self.systemComponentNotFound
        with self.assertRaises(Exception):
            raise self.systemComponentNotFound

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentNotFound

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentNotFound.__init_from_bytes__(received.to_bytes())
                received = SystemComponentNotFound.__init_from_json__(received.to_json())

        assert received == self.systemComponentNotFound
        assert received.checksum == self.systemComponentNotFound.checksum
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

        target = SystemComponentNotFound(readOnly=False)
        assert target.from_bytes(self.systemComponentNotFound.to_bytes()) == True
        assert target == self.systemComponentNotFound

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentNotFound.to_dict()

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
            alteredSystemComponentNotFound = SystemComponentNotFound(readOnly=False)
            assert alteredSystemComponentNotFound.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentNotFound.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentNotFound.clone(readOnly=False)
        assert clone != self.systemComponentNotFound

        clone._uuid = self.systemComponentNotFound.uuid
        clone._instantiationDatetime = self.systemComponentNotFound.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentNotFound.lastModificationDatetime
        assert clone == self.systemComponentNotFound
        assert self.systemComponentNotFound.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentNotFound.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentNotFound(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentNotFound.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentNotFound.to_dict()) == True
        assert target.checksum == self.systemComponentNotFound.checksum
