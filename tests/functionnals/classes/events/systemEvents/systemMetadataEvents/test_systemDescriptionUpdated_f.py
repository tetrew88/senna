"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemDescriptionUpdated import *

class Test_systemDescriptionUpdated_f(unittest.TestCase):
    """
        functional testing class of the SystemDescriptionUpdated

            attribute:
                systemDescriptionUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemDescriptionUpdated(self, readOnly: bool = False):
        return SystemDescriptionUpdated(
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
            eventType="systemDescriptionUpdated",
            event="system description updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemDescriptionUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemDescriptionUpdated",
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
            self.systemDescriptionUpdated = self.build_systemDescriptionUpdated()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemDescriptionUpdated.set_target_from_instance(source) == True
        assert self.systemDescriptionUpdated.targetId == 55
        assert self.systemDescriptionUpdated.targetClassUuid == source.uuid
        assert self.systemDescriptionUpdated.targetSystemName == source.systemName
        assert self.systemDescriptionUpdated.targetSystemMachine == source.systemMachine
        assert self.systemDescriptionUpdated.targetSystemComponentCount == 1

        assert self.systemDescriptionUpdated.treat() == True
        assert self.systemDescriptionUpdated.processed == True
        assert self.systemDescriptionUpdated.untreat() == True
        assert self.systemDescriptionUpdated.processed == False

        assert self.systemDescriptionUpdated.lock() == True
        assert self.systemDescriptionUpdated.set_target_from_instance(source) == False
        assert self.systemDescriptionUpdated.update({"targetId": 1}) == False
        assert self.systemDescriptionUpdated.unlock() == True
        assert self.systemDescriptionUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemDescriptionUpdated
        except SystemDescriptionUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemMetadataEvent):
            raise self.systemDescriptionUpdated
        with self.assertRaises(SystemEvent):
            raise self.systemDescriptionUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise self.systemDescriptionUpdated
        with self.assertRaises(ClassEvent):
            raise self.systemDescriptionUpdated
        with self.assertRaises(Event):
            raise self.systemDescriptionUpdated
        with self.assertRaises(Exception):
            raise self.systemDescriptionUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.systemDescriptionUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemDescriptionUpdated.__init_from_bytes__(received.to_bytes())
                received = SystemDescriptionUpdated.__init_from_json__(received.to_json())

        assert received == self.systemDescriptionUpdated
        assert received.checksum == self.systemDescriptionUpdated.checksum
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

        target = SystemDescriptionUpdated(readOnly=False)
        assert target.from_bytes(self.systemDescriptionUpdated.to_bytes()) == True
        assert target == self.systemDescriptionUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemDescriptionUpdated.to_dict()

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
            alteredSystemDescriptionUpdated = SystemDescriptionUpdated(readOnly=False)
            assert alteredSystemDescriptionUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemDescriptionUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemDescriptionUpdated.clone(readOnly=False)
        assert clone != self.systemDescriptionUpdated

        clone._uuid = self.systemDescriptionUpdated.uuid
        clone._instantiationDatetime = self.systemDescriptionUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.systemDescriptionUpdated.lastModificationDatetime
        assert clone == self.systemDescriptionUpdated
        assert self.systemDescriptionUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemDescriptionUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemDescriptionUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemDescriptionUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemDescriptionUpdated.to_dict()) == True
        assert target.checksum == self.systemDescriptionUpdated.checksum
