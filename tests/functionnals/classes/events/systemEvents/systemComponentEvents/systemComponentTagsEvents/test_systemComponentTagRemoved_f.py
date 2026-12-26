"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentTagsEvents.systemComponentTagRemoved import *

class Test_systemComponentTagRemoved_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentTagRemoved

            attribute:
                systemComponentTagRemoved: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentTagRemoved(self, readOnly: bool = False):
        return SystemComponentTagRemoved(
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
            eventType="systemComponentTagRemoved",
            event="system component tag removed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentTagRemoved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentTagRemoved",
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
            self.systemComponentTagRemoved = self.build_systemComponentTagRemoved()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentTagRemoved.set_target_from_instance(source) == True
        assert self.systemComponentTagRemoved.targetId == 55
        assert self.systemComponentTagRemoved.targetClassUuid == source.uuid
        assert self.systemComponentTagRemoved.targetComponentName == source.componentName
        assert self.systemComponentTagRemoved.targetComponentType == source.componentType
        assert self.systemComponentTagRemoved.targetSystemId == source.systemId

        assert self.systemComponentTagRemoved.treat() == True
        assert self.systemComponentTagRemoved.processed == True
        assert self.systemComponentTagRemoved.untreat() == True
        assert self.systemComponentTagRemoved.processed == False

        assert self.systemComponentTagRemoved.lock() == True
        assert self.systemComponentTagRemoved.set_target_from_instance(source) == False
        assert self.systemComponentTagRemoved.update({"targetId": 1}) == False
        assert self.systemComponentTagRemoved.unlock() == True
        assert self.systemComponentTagRemoved.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentTagRemoved
        except SystemComponentTagRemoved as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentTagsEvent):
            raise self.systemComponentTagRemoved
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentTagRemoved
        with self.assertRaises(ClassTagsEvent):
            raise self.systemComponentTagRemoved
        with self.assertRaises(ClassEvent):
            raise self.systemComponentTagRemoved
        with self.assertRaises(Event):
            raise self.systemComponentTagRemoved
        with self.assertRaises(Exception):
            raise self.systemComponentTagRemoved

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentTagRemoved

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentTagRemoved.__init_from_bytes__(received.to_bytes())
                received = SystemComponentTagRemoved.__init_from_json__(received.to_json())

        assert received == self.systemComponentTagRemoved
        assert received.checksum == self.systemComponentTagRemoved.checksum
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

        target = SystemComponentTagRemoved(readOnly=False)
        assert target.from_bytes(self.systemComponentTagRemoved.to_bytes()) == True
        assert target == self.systemComponentTagRemoved

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentTagRemoved.to_dict()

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
            alteredSystemComponentTagRemoved = SystemComponentTagRemoved(readOnly=False)
            assert alteredSystemComponentTagRemoved.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentTagRemoved.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentTagRemoved.clone(readOnly=False)
        assert clone != self.systemComponentTagRemoved

        clone._uuid = self.systemComponentTagRemoved.uuid
        clone._instantiationDatetime = self.systemComponentTagRemoved.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentTagRemoved.lastModificationDatetime
        assert clone == self.systemComponentTagRemoved
        assert self.systemComponentTagRemoved.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentTagRemoved.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentTagRemoved(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentTagRemoved.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentTagRemoved.to_dict()) == True
        assert target.checksum == self.systemComponentTagRemoved.checksum
