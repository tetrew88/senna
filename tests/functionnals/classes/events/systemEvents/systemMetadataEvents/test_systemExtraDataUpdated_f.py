"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemExtraDataUpdated import *

class Test_systemExtraDataUpdated_f(unittest.TestCase):
    """
        functional testing class of the SystemExtraDataUpdated

            attribute:
                systemExtraDataUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemExtraDataUpdated(self, readOnly: bool = False):
        return SystemExtraDataUpdated(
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
            eventType="systemExtraDataUpdated",
            event="system extra data updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemExtraDataUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemExtraDataUpdated",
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
            self.systemExtraDataUpdated = self.build_systemExtraDataUpdated()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemExtraDataUpdated.set_target_from_instance(source) == True
        assert self.systemExtraDataUpdated.targetId == 55
        assert self.systemExtraDataUpdated.targetClassUuid == source.uuid
        assert self.systemExtraDataUpdated.targetSystemName == source.systemName
        assert self.systemExtraDataUpdated.targetSystemMachine == source.systemMachine
        assert self.systemExtraDataUpdated.targetSystemComponentCount == 1

        assert self.systemExtraDataUpdated.treat() == True
        assert self.systemExtraDataUpdated.processed == True
        assert self.systemExtraDataUpdated.untreat() == True
        assert self.systemExtraDataUpdated.processed == False

        assert self.systemExtraDataUpdated.lock() == True
        assert self.systemExtraDataUpdated.set_target_from_instance(source) == False
        assert self.systemExtraDataUpdated.update({"targetId": 1}) == False
        assert self.systemExtraDataUpdated.unlock() == True
        assert self.systemExtraDataUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemExtraDataUpdated
        except SystemExtraDataUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemMetadataEvent):
            raise self.systemExtraDataUpdated
        with self.assertRaises(SystemEvent):
            raise self.systemExtraDataUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise self.systemExtraDataUpdated
        with self.assertRaises(ClassEvent):
            raise self.systemExtraDataUpdated
        with self.assertRaises(Event):
            raise self.systemExtraDataUpdated
        with self.assertRaises(Exception):
            raise self.systemExtraDataUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.systemExtraDataUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemExtraDataUpdated.__init_from_bytes__(received.to_bytes())
                received = SystemExtraDataUpdated.__init_from_json__(received.to_json())

        assert received == self.systemExtraDataUpdated
        assert received.checksum == self.systemExtraDataUpdated.checksum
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

        target = SystemExtraDataUpdated(readOnly=False)
        assert target.from_bytes(self.systemExtraDataUpdated.to_bytes()) == True
        assert target == self.systemExtraDataUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemExtraDataUpdated.to_dict()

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
            alteredSystemExtraDataUpdated = SystemExtraDataUpdated(readOnly=False)
            assert alteredSystemExtraDataUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemExtraDataUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemExtraDataUpdated.clone(readOnly=False)
        assert clone != self.systemExtraDataUpdated

        clone._uuid = self.systemExtraDataUpdated.uuid
        clone._instantiationDatetime = self.systemExtraDataUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.systemExtraDataUpdated.lastModificationDatetime
        assert clone == self.systemExtraDataUpdated
        assert self.systemExtraDataUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemExtraDataUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemExtraDataUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemExtraDataUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemExtraDataUpdated.to_dict()) == True
        assert target.checksum == self.systemExtraDataUpdated.checksum
