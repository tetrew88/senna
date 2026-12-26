"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentTagsEvents.systemComponentTagAdded import *

class Test_systemComponentTagAdded_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentTagAdded

            attribute:
                systemComponentTagAdded: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentTagAdded(self, readOnly: bool = False):
        return SystemComponentTagAdded(
            id=1,
            targetTag="office",
            tagAction="added",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentTagAdded",
            event="system component tag added",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentTagAdded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentTagAdded",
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
            self.systemComponentTagAdded = self.build_systemComponentTagAdded()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentTagAdded.set_target_from_instance(source) == True
        assert self.systemComponentTagAdded.targetId == 55
        assert self.systemComponentTagAdded.targetClassUuid == source.uuid
        assert self.systemComponentTagAdded.targetComponentName == source.componentName
        assert self.systemComponentTagAdded.targetComponentType == source.componentType
        assert self.systemComponentTagAdded.targetSystemId == source.systemId

        assert self.systemComponentTagAdded.treat() == True
        assert self.systemComponentTagAdded.processed == True
        assert self.systemComponentTagAdded.untreat() == True
        assert self.systemComponentTagAdded.processed == False

        assert self.systemComponentTagAdded.lock() == True
        assert self.systemComponentTagAdded.set_target_from_instance(source) == False
        assert self.systemComponentTagAdded.update({"targetId": 1}) == False
        assert self.systemComponentTagAdded.unlock() == True
        assert self.systemComponentTagAdded.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentTagAdded
        except SystemComponentTagAdded as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentTagsEvent):
            raise self.systemComponentTagAdded
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentTagAdded
        with self.assertRaises(ClassTagsEvent):
            raise self.systemComponentTagAdded
        with self.assertRaises(ClassEvent):
            raise self.systemComponentTagAdded
        with self.assertRaises(Event):
            raise self.systemComponentTagAdded
        with self.assertRaises(Exception):
            raise self.systemComponentTagAdded

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentTagAdded

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentTagAdded.__init_from_bytes__(received.to_bytes())
                received = SystemComponentTagAdded.__init_from_json__(received.to_json())

        assert received == self.systemComponentTagAdded
        assert received.checksum == self.systemComponentTagAdded.checksum
        assert received.targetTag == "office"
        assert received.tagAction == "added"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentTagAdded(readOnly=False)
        assert target.from_bytes(self.systemComponentTagAdded.to_bytes()) == True
        assert target == self.systemComponentTagAdded

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentTagAdded.to_dict()

        for key, alteredValue in [
            ("targetTag", "home"),
            ("tagAction", "removed"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentTagAdded = SystemComponentTagAdded(readOnly=False)
            assert alteredSystemComponentTagAdded.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentTagAdded.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentTagAdded.clone(readOnly=False)
        assert clone != self.systemComponentTagAdded

        clone._uuid = self.systemComponentTagAdded.uuid
        clone._instantiationDatetime = self.systemComponentTagAdded.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentTagAdded.lastModificationDatetime
        assert clone == self.systemComponentTagAdded
        assert self.systemComponentTagAdded.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentTagAdded.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentTagAdded(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentTagAdded.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentTagAdded.to_dict()) == True
        assert target.checksum == self.systemComponentTagAdded.checksum
