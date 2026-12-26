"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemSourceNameUpdated import *

class Test_systemSourceNameUpdated_f(unittest.TestCase):
    """
        functional testing class of the SystemSourceNameUpdated

            attribute:
                systemSourceNameUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemSourceNameUpdated(self, readOnly: bool = False):
        return SystemSourceNameUpdated(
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
            eventType="systemSourceNameUpdated",
            event="system source name updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemSourceNameUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemSourceNameUpdated",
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
            self.systemSourceNameUpdated = self.build_systemSourceNameUpdated()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemSourceNameUpdated.set_target_from_instance(source) == True
        assert self.systemSourceNameUpdated.targetId == 55
        assert self.systemSourceNameUpdated.targetClassUuid == source.uuid
        assert self.systemSourceNameUpdated.targetSystemName == source.systemName
        assert self.systemSourceNameUpdated.targetSystemMachine == source.systemMachine
        assert self.systemSourceNameUpdated.targetSystemComponentCount == 1

        assert self.systemSourceNameUpdated.treat() == True
        assert self.systemSourceNameUpdated.processed == True
        assert self.systemSourceNameUpdated.untreat() == True
        assert self.systemSourceNameUpdated.processed == False

        assert self.systemSourceNameUpdated.lock() == True
        assert self.systemSourceNameUpdated.set_target_from_instance(source) == False
        assert self.systemSourceNameUpdated.update({"targetId": 1}) == False
        assert self.systemSourceNameUpdated.unlock() == True
        assert self.systemSourceNameUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemSourceNameUpdated
        except SystemSourceNameUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemMetadataEvent):
            raise self.systemSourceNameUpdated
        with self.assertRaises(SystemEvent):
            raise self.systemSourceNameUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise self.systemSourceNameUpdated
        with self.assertRaises(ClassEvent):
            raise self.systemSourceNameUpdated
        with self.assertRaises(Event):
            raise self.systemSourceNameUpdated
        with self.assertRaises(Exception):
            raise self.systemSourceNameUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.systemSourceNameUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemSourceNameUpdated.__init_from_bytes__(received.to_bytes())
                received = SystemSourceNameUpdated.__init_from_json__(received.to_json())

        assert received == self.systemSourceNameUpdated
        assert received.checksum == self.systemSourceNameUpdated.checksum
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

        target = SystemSourceNameUpdated(readOnly=False)
        assert target.from_bytes(self.systemSourceNameUpdated.to_bytes()) == True
        assert target == self.systemSourceNameUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemSourceNameUpdated.to_dict()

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
            alteredSystemSourceNameUpdated = SystemSourceNameUpdated(readOnly=False)
            assert alteredSystemSourceNameUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemSourceNameUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemSourceNameUpdated.clone(readOnly=False)
        assert clone != self.systemSourceNameUpdated

        clone._uuid = self.systemSourceNameUpdated.uuid
        clone._instantiationDatetime = self.systemSourceNameUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.systemSourceNameUpdated.lastModificationDatetime
        assert clone == self.systemSourceNameUpdated
        assert self.systemSourceNameUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemSourceNameUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemSourceNameUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemSourceNameUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemSourceNameUpdated.to_dict()) == True
        assert target.checksum == self.systemSourceNameUpdated.checksum
