"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemComponentRemoved import *

class Test_systemComponentRemoved_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentRemoved

            attribute:
                systemComponentRemoved: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentRemoved(self, readOnly: bool = False):
        return SystemComponentRemoved(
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
            eventType="systemComponentRemoved",
            event="system component removed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentRemoved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentRemoved",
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
            self.systemComponentRemoved = self.build_systemComponentRemoved()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentRemoved.set_target_from_instance(source) == True
        assert self.systemComponentRemoved.targetId == 55
        assert self.systemComponentRemoved.targetClassUuid == source.uuid
        assert self.systemComponentRemoved.targetSystemName == source.systemName
        assert self.systemComponentRemoved.targetSystemMachine == source.systemMachine
        assert self.systemComponentRemoved.targetSystemComponentCount == 1

        assert self.systemComponentRemoved.treat() == True
        assert self.systemComponentRemoved.processed == True
        assert self.systemComponentRemoved.untreat() == True
        assert self.systemComponentRemoved.processed == False

        assert self.systemComponentRemoved.lock() == True
        assert self.systemComponentRemoved.set_target_from_instance(source) == False
        assert self.systemComponentRemoved.update({"targetId": 1}) == False
        assert self.systemComponentRemoved.unlock() == True
        assert self.systemComponentRemoved.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentRemoved
        except SystemComponentRemoved as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemMetadataEvent):
            raise self.systemComponentRemoved
        with self.assertRaises(SystemEvent):
            raise self.systemComponentRemoved
        with self.assertRaises(ClassMetadataEvent):
            raise self.systemComponentRemoved
        with self.assertRaises(ClassEvent):
            raise self.systemComponentRemoved
        with self.assertRaises(Event):
            raise self.systemComponentRemoved
        with self.assertRaises(Exception):
            raise self.systemComponentRemoved

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentRemoved

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentRemoved.__init_from_bytes__(received.to_bytes())
                received = SystemComponentRemoved.__init_from_json__(received.to_json())

        assert received == self.systemComponentRemoved
        assert received.checksum == self.systemComponentRemoved.checksum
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

        target = SystemComponentRemoved(readOnly=False)
        assert target.from_bytes(self.systemComponentRemoved.to_bytes()) == True
        assert target == self.systemComponentRemoved

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentRemoved.to_dict()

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
            alteredSystemComponentRemoved = SystemComponentRemoved(readOnly=False)
            assert alteredSystemComponentRemoved.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentRemoved.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentRemoved.clone(readOnly=False)
        assert clone != self.systemComponentRemoved

        clone._uuid = self.systemComponentRemoved.uuid
        clone._instantiationDatetime = self.systemComponentRemoved.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentRemoved.lastModificationDatetime
        assert clone == self.systemComponentRemoved
        assert self.systemComponentRemoved.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentRemoved.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentRemoved(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentRemoved.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentRemoved.to_dict()) == True
        assert target.checksum == self.systemComponentRemoved.checksum
