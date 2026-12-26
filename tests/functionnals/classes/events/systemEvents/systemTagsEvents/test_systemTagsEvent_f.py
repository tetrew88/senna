"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemTagsEvents.systemTagsEvent import *

class Test_systemTagsEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemTagsEvent

            attribute:
                systemTagsEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemTagsEvent(self, readOnly: bool = False):
        return SystemTagsEvent(
            id=1,
            tagAction="added",
            targetTag="office",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemTagsEvent",
            event="system tags event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemTagsEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemTagsEvent",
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
            self.systemTagsEvent = self.build_systemTagsEvent()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemTagsEvent.set_target_from_instance(source) == True
        assert self.systemTagsEvent.targetId == 55
        assert self.systemTagsEvent.targetClassUuid == source.uuid
        assert self.systemTagsEvent.targetSystemName == source.systemName
        assert self.systemTagsEvent.targetSystemMachine == source.systemMachine
        assert self.systemTagsEvent.targetSystemComponentCount == 1

        assert self.systemTagsEvent.treat() == True
        assert self.systemTagsEvent.processed == True
        assert self.systemTagsEvent.untreat() == True
        assert self.systemTagsEvent.processed == False

        assert self.systemTagsEvent.lock() == True
        assert self.systemTagsEvent.set_target_from_instance(source) == False
        assert self.systemTagsEvent.update({"targetId": 1}) == False
        assert self.systemTagsEvent.unlock() == True
        assert self.systemTagsEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemTagsEvent
        except SystemTagsEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemEvent):
            raise self.systemTagsEvent
        with self.assertRaises(ClassTagsEvent):
            raise self.systemTagsEvent
        with self.assertRaises(ClassEvent):
            raise self.systemTagsEvent
        with self.assertRaises(Event):
            raise self.systemTagsEvent
        with self.assertRaises(Exception):
            raise self.systemTagsEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemTagsEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemTagsEvent.__init_from_bytes__(received.to_bytes())
                received = SystemTagsEvent.__init_from_json__(received.to_json())

        assert received == self.systemTagsEvent
        assert received.checksum == self.systemTagsEvent.checksum
        assert received.tagAction == "added"
        assert received.targetTag == "office"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemTagsEvent(readOnly=False)
        assert target.from_bytes(self.systemTagsEvent.to_bytes()) == True
        assert target == self.systemTagsEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemTagsEvent.to_dict()

        for key, alteredValue in [
            ("tagAction", "removed"),
            ("targetTag", "home"),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemTagsEvent = SystemTagsEvent(readOnly=False)
            assert alteredSystemTagsEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemTagsEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemTagsEvent.clone(readOnly=False)
        assert clone != self.systemTagsEvent

        clone._uuid = self.systemTagsEvent.uuid
        clone._instantiationDatetime = self.systemTagsEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemTagsEvent.lastModificationDatetime
        assert clone == self.systemTagsEvent
        assert self.systemTagsEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemTagsEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemTagsEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemTagsEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemTagsEvent.to_dict()) == True
        assert target.checksum == self.systemTagsEvent.checksum
