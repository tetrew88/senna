"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemTagsEvents.systemTagRemoved import *

class Test_systemTagRemoved_f(unittest.TestCase):
    """
        functional testing class of the SystemTagRemoved

            attribute:
                systemTagRemoved: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemTagRemoved(self, readOnly: bool = False):
        return SystemTagRemoved(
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
            eventType="systemTagRemoved",
            event="system tag removed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemTagRemoved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemTagRemoved",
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
            self.systemTagRemoved = self.build_systemTagRemoved()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemTagRemoved.set_target_from_instance(source) == True
        assert self.systemTagRemoved.targetId == 55
        assert self.systemTagRemoved.targetClassUuid == source.uuid
        assert self.systemTagRemoved.targetSystemName == source.systemName
        assert self.systemTagRemoved.targetSystemMachine == source.systemMachine
        assert self.systemTagRemoved.targetSystemComponentCount == 1

        assert self.systemTagRemoved.treat() == True
        assert self.systemTagRemoved.processed == True
        assert self.systemTagRemoved.untreat() == True
        assert self.systemTagRemoved.processed == False

        assert self.systemTagRemoved.lock() == True
        assert self.systemTagRemoved.set_target_from_instance(source) == False
        assert self.systemTagRemoved.update({"targetId": 1}) == False
        assert self.systemTagRemoved.unlock() == True
        assert self.systemTagRemoved.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemTagRemoved
        except SystemTagRemoved as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemTagsEvent):
            raise self.systemTagRemoved
        with self.assertRaises(SystemEvent):
            raise self.systemTagRemoved
        with self.assertRaises(ClassTagsEvent):
            raise self.systemTagRemoved
        with self.assertRaises(ClassEvent):
            raise self.systemTagRemoved
        with self.assertRaises(Event):
            raise self.systemTagRemoved
        with self.assertRaises(Exception):
            raise self.systemTagRemoved

    def test_scenario_serialization_pipeline(self):
        received = self.systemTagRemoved

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemTagRemoved.__init_from_bytes__(received.to_bytes())
                received = SystemTagRemoved.__init_from_json__(received.to_json())

        assert received == self.systemTagRemoved
        assert received.checksum == self.systemTagRemoved.checksum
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

        target = SystemTagRemoved(readOnly=False)
        assert target.from_bytes(self.systemTagRemoved.to_bytes()) == True
        assert target == self.systemTagRemoved

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemTagRemoved.to_dict()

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
            alteredSystemTagRemoved = SystemTagRemoved(readOnly=False)
            assert alteredSystemTagRemoved.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemTagRemoved.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemTagRemoved.clone(readOnly=False)
        assert clone != self.systemTagRemoved

        clone._uuid = self.systemTagRemoved.uuid
        clone._instantiationDatetime = self.systemTagRemoved.instantiationDatetime
        clone._lastModificationDatetime = self.systemTagRemoved.lastModificationDatetime
        assert clone == self.systemTagRemoved
        assert self.systemTagRemoved.diff(clone) == {}

        clone.targetId = 88
        assert self.systemTagRemoved.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemTagRemoved(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemTagRemoved.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemTagRemoved.to_dict()) == True
        assert target.checksum == self.systemTagRemoved.checksum
