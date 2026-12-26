"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemTagsEvents.systemTagsUpdated import *

class Test_systemTagsUpdated_f(unittest.TestCase):
    """
        functional testing class of the SystemTagsUpdated

            attribute:
                systemTagsUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemTagsUpdated(self, readOnly: bool = False):
        return SystemTagsUpdated(
            id=1,
            targetTag="office",
            tagAction="added",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemTagsUpdated",
            event="system tags updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemTagsUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemTagsUpdated",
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
            self.systemTagsUpdated = self.build_systemTagsUpdated()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemTagsUpdated.set_target_from_instance(source) == True
        assert self.systemTagsUpdated.targetId == 55
        assert self.systemTagsUpdated.targetClassUuid == source.uuid
        assert self.systemTagsUpdated.targetSystemName == source.systemName
        assert self.systemTagsUpdated.targetSystemMachine == source.systemMachine
        assert self.systemTagsUpdated.targetSystemComponentCount == 1

        assert self.systemTagsUpdated.treat() == True
        assert self.systemTagsUpdated.processed == True
        assert self.systemTagsUpdated.untreat() == True
        assert self.systemTagsUpdated.processed == False

        assert self.systemTagsUpdated.lock() == True
        assert self.systemTagsUpdated.set_target_from_instance(source) == False
        assert self.systemTagsUpdated.update({"targetId": 1}) == False
        assert self.systemTagsUpdated.unlock() == True
        assert self.systemTagsUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemTagsUpdated
        except SystemTagsUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemTagsEvent):
            raise self.systemTagsUpdated
        with self.assertRaises(SystemEvent):
            raise self.systemTagsUpdated
        with self.assertRaises(ClassTagsEvent):
            raise self.systemTagsUpdated
        with self.assertRaises(ClassEvent):
            raise self.systemTagsUpdated
        with self.assertRaises(Event):
            raise self.systemTagsUpdated
        with self.assertRaises(Exception):
            raise self.systemTagsUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.systemTagsUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemTagsUpdated.__init_from_bytes__(received.to_bytes())
                received = SystemTagsUpdated.__init_from_json__(received.to_json())

        assert received == self.systemTagsUpdated
        assert received.checksum == self.systemTagsUpdated.checksum
        assert received.targetTag == "office"
        assert received.tagAction == "added"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemTagsUpdated(readOnly=False)
        assert target.from_bytes(self.systemTagsUpdated.to_bytes()) == True
        assert target == self.systemTagsUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemTagsUpdated.to_dict()

        for key, alteredValue in [
            ("targetTag", "home"),
            ("tagAction", "removed"),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemTagsUpdated = SystemTagsUpdated(readOnly=False)
            assert alteredSystemTagsUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemTagsUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemTagsUpdated.clone(readOnly=False)
        assert clone != self.systemTagsUpdated

        clone._uuid = self.systemTagsUpdated.uuid
        clone._instantiationDatetime = self.systemTagsUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.systemTagsUpdated.lastModificationDatetime
        assert clone == self.systemTagsUpdated
        assert self.systemTagsUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemTagsUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemTagsUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemTagsUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemTagsUpdated.to_dict()) == True
        assert target.checksum == self.systemTagsUpdated.checksum
