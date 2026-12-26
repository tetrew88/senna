"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentTagsEvents.systemComponentTagsUpdated import *

class Test_systemComponentTagsUpdated_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentTagsUpdated

            attribute:
                systemComponentTagsUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentTagsUpdated(self, readOnly: bool = False):
        return SystemComponentTagsUpdated(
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
            eventType="systemComponentTagsUpdated",
            event="system component tags updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentTagsUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentTagsUpdated",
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
            self.systemComponentTagsUpdated = self.build_systemComponentTagsUpdated()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentTagsUpdated.set_target_from_instance(source) == True
        assert self.systemComponentTagsUpdated.targetId == 55
        assert self.systemComponentTagsUpdated.targetClassUuid == source.uuid
        assert self.systemComponentTagsUpdated.targetComponentName == source.componentName
        assert self.systemComponentTagsUpdated.targetComponentType == source.componentType
        assert self.systemComponentTagsUpdated.targetSystemId == source.systemId

        assert self.systemComponentTagsUpdated.treat() == True
        assert self.systemComponentTagsUpdated.processed == True
        assert self.systemComponentTagsUpdated.untreat() == True
        assert self.systemComponentTagsUpdated.processed == False

        assert self.systemComponentTagsUpdated.lock() == True
        assert self.systemComponentTagsUpdated.set_target_from_instance(source) == False
        assert self.systemComponentTagsUpdated.update({"targetId": 1}) == False
        assert self.systemComponentTagsUpdated.unlock() == True
        assert self.systemComponentTagsUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentTagsUpdated
        except SystemComponentTagsUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentTagsEvent):
            raise self.systemComponentTagsUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentTagsUpdated
        with self.assertRaises(ClassTagsEvent):
            raise self.systemComponentTagsUpdated
        with self.assertRaises(ClassEvent):
            raise self.systemComponentTagsUpdated
        with self.assertRaises(Event):
            raise self.systemComponentTagsUpdated
        with self.assertRaises(Exception):
            raise self.systemComponentTagsUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentTagsUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentTagsUpdated.__init_from_bytes__(received.to_bytes())
                received = SystemComponentTagsUpdated.__init_from_json__(received.to_json())

        assert received == self.systemComponentTagsUpdated
        assert received.checksum == self.systemComponentTagsUpdated.checksum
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

        target = SystemComponentTagsUpdated(readOnly=False)
        assert target.from_bytes(self.systemComponentTagsUpdated.to_bytes()) == True
        assert target == self.systemComponentTagsUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentTagsUpdated.to_dict()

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
            alteredSystemComponentTagsUpdated = SystemComponentTagsUpdated(readOnly=False)
            assert alteredSystemComponentTagsUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentTagsUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentTagsUpdated.clone(readOnly=False)
        assert clone != self.systemComponentTagsUpdated

        clone._uuid = self.systemComponentTagsUpdated.uuid
        clone._instantiationDatetime = self.systemComponentTagsUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentTagsUpdated.lastModificationDatetime
        assert clone == self.systemComponentTagsUpdated
        assert self.systemComponentTagsUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentTagsUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentTagsUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentTagsUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentTagsUpdated.to_dict()) == True
        assert target.checksum == self.systemComponentTagsUpdated.checksum
