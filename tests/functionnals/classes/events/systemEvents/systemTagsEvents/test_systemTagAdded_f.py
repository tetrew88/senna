"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemTagsEvents.systemTagAdded import *

class Test_systemTagAdded_f(unittest.TestCase):
    """
        functional testing class of the SystemTagAdded

            attribute:
                systemTagAdded: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemTagAdded(self, readOnly: bool = False):
        return SystemTagAdded(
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
            eventType="systemTagAdded",
            event="system tag added",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemTagAdded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemTagAdded",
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
            self.systemTagAdded = self.build_systemTagAdded()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemTagAdded.set_target_from_instance(source) == True
        assert self.systemTagAdded.targetId == 55
        assert self.systemTagAdded.targetClassUuid == source.uuid
        assert self.systemTagAdded.targetSystemName == source.systemName
        assert self.systemTagAdded.targetSystemMachine == source.systemMachine
        assert self.systemTagAdded.targetSystemComponentCount == 1

        assert self.systemTagAdded.treat() == True
        assert self.systemTagAdded.processed == True
        assert self.systemTagAdded.untreat() == True
        assert self.systemTagAdded.processed == False

        assert self.systemTagAdded.lock() == True
        assert self.systemTagAdded.set_target_from_instance(source) == False
        assert self.systemTagAdded.update({"targetId": 1}) == False
        assert self.systemTagAdded.unlock() == True
        assert self.systemTagAdded.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemTagAdded
        except SystemTagAdded as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemTagsEvent):
            raise self.systemTagAdded
        with self.assertRaises(SystemEvent):
            raise self.systemTagAdded
        with self.assertRaises(ClassTagsEvent):
            raise self.systemTagAdded
        with self.assertRaises(ClassEvent):
            raise self.systemTagAdded
        with self.assertRaises(Event):
            raise self.systemTagAdded
        with self.assertRaises(Exception):
            raise self.systemTagAdded

    def test_scenario_serialization_pipeline(self):
        received = self.systemTagAdded

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemTagAdded.__init_from_bytes__(received.to_bytes())
                received = SystemTagAdded.__init_from_json__(received.to_json())

        assert received == self.systemTagAdded
        assert received.checksum == self.systemTagAdded.checksum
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

        target = SystemTagAdded(readOnly=False)
        assert target.from_bytes(self.systemTagAdded.to_bytes()) == True
        assert target == self.systemTagAdded

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemTagAdded.to_dict()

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
            alteredSystemTagAdded = SystemTagAdded(readOnly=False)
            assert alteredSystemTagAdded.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemTagAdded.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemTagAdded.clone(readOnly=False)
        assert clone != self.systemTagAdded

        clone._uuid = self.systemTagAdded.uuid
        clone._instantiationDatetime = self.systemTagAdded.instantiationDatetime
        clone._lastModificationDatetime = self.systemTagAdded.lastModificationDatetime
        assert clone == self.systemTagAdded
        assert self.systemTagAdded.diff(clone) == {}

        clone.targetId = 88
        assert self.systemTagAdded.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemTagAdded(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemTagAdded.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemTagAdded.to_dict()) == True
        assert target.checksum == self.systemTagAdded.checksum
