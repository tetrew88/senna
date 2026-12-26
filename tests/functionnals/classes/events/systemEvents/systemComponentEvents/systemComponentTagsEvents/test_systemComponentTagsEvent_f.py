"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentTagsEvents.systemComponentTagsEvent import *

class Test_systemComponentTagsEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentTagsEvent

            attribute:
                systemComponentTagsEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentTagsEvent(self, readOnly: bool = False):
        return SystemComponentTagsEvent(
            id=1,
            tagAction="added",
            targetTag="office",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentTagsEvent",
            event="system component tags event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentTagsEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentTagsEvent",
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
            self.systemComponentTagsEvent = self.build_systemComponentTagsEvent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentTagsEvent.set_target_from_instance(source) == True
        assert self.systemComponentTagsEvent.targetId == 55
        assert self.systemComponentTagsEvent.targetClassUuid == source.uuid
        assert self.systemComponentTagsEvent.targetComponentName == source.componentName
        assert self.systemComponentTagsEvent.targetComponentType == source.componentType
        assert self.systemComponentTagsEvent.targetSystemId == source.systemId

        assert self.systemComponentTagsEvent.treat() == True
        assert self.systemComponentTagsEvent.processed == True
        assert self.systemComponentTagsEvent.untreat() == True
        assert self.systemComponentTagsEvent.processed == False

        assert self.systemComponentTagsEvent.lock() == True
        assert self.systemComponentTagsEvent.set_target_from_instance(source) == False
        assert self.systemComponentTagsEvent.update({"targetId": 1}) == False
        assert self.systemComponentTagsEvent.unlock() == True
        assert self.systemComponentTagsEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentTagsEvent
        except SystemComponentTagsEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentTagsEvent
        with self.assertRaises(ClassTagsEvent):
            raise self.systemComponentTagsEvent
        with self.assertRaises(ClassEvent):
            raise self.systemComponentTagsEvent
        with self.assertRaises(Event):
            raise self.systemComponentTagsEvent
        with self.assertRaises(Exception):
            raise self.systemComponentTagsEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentTagsEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentTagsEvent.__init_from_bytes__(received.to_bytes())
                received = SystemComponentTagsEvent.__init_from_json__(received.to_json())

        assert received == self.systemComponentTagsEvent
        assert received.checksum == self.systemComponentTagsEvent.checksum
        assert received.tagAction == "added"
        assert received.targetTag == "office"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentTagsEvent(readOnly=False)
        assert target.from_bytes(self.systemComponentTagsEvent.to_bytes()) == True
        assert target == self.systemComponentTagsEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentTagsEvent.to_dict()

        for key, alteredValue in [
            ("tagAction", "removed"),
            ("targetTag", "home"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentTagsEvent = SystemComponentTagsEvent(readOnly=False)
            assert alteredSystemComponentTagsEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentTagsEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentTagsEvent.clone(readOnly=False)
        assert clone != self.systemComponentTagsEvent

        clone._uuid = self.systemComponentTagsEvent.uuid
        clone._instantiationDatetime = self.systemComponentTagsEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentTagsEvent.lastModificationDatetime
        assert clone == self.systemComponentTagsEvent
        assert self.systemComponentTagsEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentTagsEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentTagsEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentTagsEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentTagsEvent.to_dict()) == True
        assert target.checksum == self.systemComponentTagsEvent.checksum
