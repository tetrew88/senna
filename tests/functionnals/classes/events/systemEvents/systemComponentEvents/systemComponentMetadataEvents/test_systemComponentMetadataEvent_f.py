"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentMetadataEvent import *

class Test_systemComponentMetadataEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentMetadataEvent

            attribute:
                systemComponentMetadataEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentMetadataEvent(self, readOnly: bool = False):
        return SystemComponentMetadataEvent(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentMetadataEvent",
            event="system component metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentMetadataEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentMetadataEvent",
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
            self.systemComponentMetadataEvent = self.build_systemComponentMetadataEvent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentMetadataEvent.set_target_from_instance(source) == True
        assert self.systemComponentMetadataEvent.targetId == 55
        assert self.systemComponentMetadataEvent.targetClassUuid == source.uuid
        assert self.systemComponentMetadataEvent.targetComponentName == source.componentName
        assert self.systemComponentMetadataEvent.targetComponentType == source.componentType
        assert self.systemComponentMetadataEvent.targetSystemId == source.systemId

        assert self.systemComponentMetadataEvent.treat() == True
        assert self.systemComponentMetadataEvent.processed == True
        assert self.systemComponentMetadataEvent.untreat() == True
        assert self.systemComponentMetadataEvent.processed == False

        assert self.systemComponentMetadataEvent.lock() == True
        assert self.systemComponentMetadataEvent.set_target_from_instance(source) == False
        assert self.systemComponentMetadataEvent.update({"targetId": 1}) == False
        assert self.systemComponentMetadataEvent.unlock() == True
        assert self.systemComponentMetadataEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentMetadataEvent
        except SystemComponentMetadataEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentMetadataEvent
        with self.assertRaises(ClassMetadataEvent):
            raise self.systemComponentMetadataEvent
        with self.assertRaises(ClassEvent):
            raise self.systemComponentMetadataEvent
        with self.assertRaises(Event):
            raise self.systemComponentMetadataEvent
        with self.assertRaises(Exception):
            raise self.systemComponentMetadataEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentMetadataEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentMetadataEvent.__init_from_bytes__(received.to_bytes())
                received = SystemComponentMetadataEvent.__init_from_json__(received.to_json())

        assert received == self.systemComponentMetadataEvent
        assert received.checksum == self.systemComponentMetadataEvent.checksum
        assert received.metadataField == "description"
        assert received.modifiedKeys == ["description"]
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentMetadataEvent(readOnly=False)
        assert target.from_bytes(self.systemComponentMetadataEvent.to_bytes()) == True
        assert target == self.systemComponentMetadataEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentMetadataEvent.to_dict()

        for key, alteredValue in [
            ("metadataField", "tags"),
            ("modifiedKeys", ["tags"]),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentMetadataEvent = SystemComponentMetadataEvent(readOnly=False)
            assert alteredSystemComponentMetadataEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentMetadataEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentMetadataEvent.clone(readOnly=False)
        assert clone != self.systemComponentMetadataEvent

        clone._uuid = self.systemComponentMetadataEvent.uuid
        clone._instantiationDatetime = self.systemComponentMetadataEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentMetadataEvent.lastModificationDatetime
        assert clone == self.systemComponentMetadataEvent
        assert self.systemComponentMetadataEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentMetadataEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentMetadataEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentMetadataEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentMetadataEvent.to_dict()) == True
        assert target.checksum == self.systemComponentMetadataEvent.checksum
