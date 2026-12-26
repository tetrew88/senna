"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemComponentAdded import *

class Test_systemComponentAdded_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentAdded

            attribute:
                systemComponentAdded: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentAdded(self, readOnly: bool = False):
        return SystemComponentAdded(
            id=1,
            modifiedKeys=["description"],
            metadataField="description",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentAdded",
            event="system component added",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentAdded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentAdded",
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
            self.systemComponentAdded = self.build_systemComponentAdded()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentAdded.set_target_from_instance(source) == True
        assert self.systemComponentAdded.targetId == 55
        assert self.systemComponentAdded.targetClassUuid == source.uuid
        assert self.systemComponentAdded.targetSystemName == source.systemName
        assert self.systemComponentAdded.targetSystemMachine == source.systemMachine
        assert self.systemComponentAdded.targetSystemComponentCount == 1

        assert self.systemComponentAdded.treat() == True
        assert self.systemComponentAdded.processed == True
        assert self.systemComponentAdded.untreat() == True
        assert self.systemComponentAdded.processed == False

        assert self.systemComponentAdded.lock() == True
        assert self.systemComponentAdded.set_target_from_instance(source) == False
        assert self.systemComponentAdded.update({"targetId": 1}) == False
        assert self.systemComponentAdded.unlock() == True
        assert self.systemComponentAdded.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentAdded
        except SystemComponentAdded as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemMetadataEvent):
            raise self.systemComponentAdded
        with self.assertRaises(SystemEvent):
            raise self.systemComponentAdded
        with self.assertRaises(ClassMetadataEvent):
            raise self.systemComponentAdded
        with self.assertRaises(ClassEvent):
            raise self.systemComponentAdded
        with self.assertRaises(Event):
            raise self.systemComponentAdded
        with self.assertRaises(Exception):
            raise self.systemComponentAdded

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentAdded

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentAdded.__init_from_bytes__(received.to_bytes())
                received = SystemComponentAdded.__init_from_json__(received.to_json())

        assert received == self.systemComponentAdded
        assert received.checksum == self.systemComponentAdded.checksum
        assert received.modifiedKeys == ["description"]
        assert received.metadataField == "description"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentAdded(readOnly=False)
        assert target.from_bytes(self.systemComponentAdded.to_bytes()) == True
        assert target == self.systemComponentAdded

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentAdded.to_dict()

        for key, alteredValue in [
            ("modifiedKeys", ["tags"]),
            ("metadataField", "tags"),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentAdded = SystemComponentAdded(readOnly=False)
            assert alteredSystemComponentAdded.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentAdded.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentAdded.clone(readOnly=False)
        assert clone != self.systemComponentAdded

        clone._uuid = self.systemComponentAdded.uuid
        clone._instantiationDatetime = self.systemComponentAdded.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentAdded.lastModificationDatetime
        assert clone == self.systemComponentAdded
        assert self.systemComponentAdded.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentAdded.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentAdded(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentAdded.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentAdded.to_dict()) == True
        assert target.checksum == self.systemComponentAdded.checksum
