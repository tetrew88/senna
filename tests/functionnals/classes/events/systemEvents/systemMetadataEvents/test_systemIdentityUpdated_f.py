"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemIdentityUpdated import *

class Test_systemIdentityUpdated_f(unittest.TestCase):
    """
        functional testing class of the SystemIdentityUpdated

            attribute:
                systemIdentityUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemIdentityUpdated(self, readOnly: bool = False):
        return SystemIdentityUpdated(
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
            eventType="systemIdentityUpdated",
            event="system identity updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemIdentityUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemIdentityUpdated",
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
            self.systemIdentityUpdated = self.build_systemIdentityUpdated()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemIdentityUpdated.set_target_from_instance(source) == True
        assert self.systemIdentityUpdated.targetId == 55
        assert self.systemIdentityUpdated.targetClassUuid == source.uuid
        assert self.systemIdentityUpdated.targetSystemName == source.systemName
        assert self.systemIdentityUpdated.targetSystemMachine == source.systemMachine
        assert self.systemIdentityUpdated.targetSystemComponentCount == 1

        assert self.systemIdentityUpdated.treat() == True
        assert self.systemIdentityUpdated.processed == True
        assert self.systemIdentityUpdated.untreat() == True
        assert self.systemIdentityUpdated.processed == False

        assert self.systemIdentityUpdated.lock() == True
        assert self.systemIdentityUpdated.set_target_from_instance(source) == False
        assert self.systemIdentityUpdated.update({"targetId": 1}) == False
        assert self.systemIdentityUpdated.unlock() == True
        assert self.systemIdentityUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemIdentityUpdated
        except SystemIdentityUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemMetadataEvent):
            raise self.systemIdentityUpdated
        with self.assertRaises(SystemEvent):
            raise self.systemIdentityUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise self.systemIdentityUpdated
        with self.assertRaises(ClassEvent):
            raise self.systemIdentityUpdated
        with self.assertRaises(Event):
            raise self.systemIdentityUpdated
        with self.assertRaises(Exception):
            raise self.systemIdentityUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.systemIdentityUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemIdentityUpdated.__init_from_bytes__(received.to_bytes())
                received = SystemIdentityUpdated.__init_from_json__(received.to_json())

        assert received == self.systemIdentityUpdated
        assert received.checksum == self.systemIdentityUpdated.checksum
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

        target = SystemIdentityUpdated(readOnly=False)
        assert target.from_bytes(self.systemIdentityUpdated.to_bytes()) == True
        assert target == self.systemIdentityUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemIdentityUpdated.to_dict()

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
            alteredSystemIdentityUpdated = SystemIdentityUpdated(readOnly=False)
            assert alteredSystemIdentityUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemIdentityUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemIdentityUpdated.clone(readOnly=False)
        assert clone != self.systemIdentityUpdated

        clone._uuid = self.systemIdentityUpdated.uuid
        clone._instantiationDatetime = self.systemIdentityUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.systemIdentityUpdated.lastModificationDatetime
        assert clone == self.systemIdentityUpdated
        assert self.systemIdentityUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemIdentityUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemIdentityUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemIdentityUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemIdentityUpdated.to_dict()) == True
        assert target.checksum == self.systemIdentityUpdated.checksum
