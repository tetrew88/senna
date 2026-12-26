"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentSourceNameUpdated import *

class Test_systemComponentSourceNameUpdated_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentSourceNameUpdated

            attribute:
                systemComponentSourceNameUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentSourceNameUpdated(self, readOnly: bool = False):
        return SystemComponentSourceNameUpdated(
            id=1,
            modifiedKeys=["description"],
            metadataField="description",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentSourceNameUpdated",
            event="system component source name updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentSourceNameUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentSourceNameUpdated",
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
            self.systemComponentSourceNameUpdated = self.build_systemComponentSourceNameUpdated()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentSourceNameUpdated.set_target_from_instance(source) == True
        assert self.systemComponentSourceNameUpdated.targetId == 55
        assert self.systemComponentSourceNameUpdated.targetClassUuid == source.uuid
        assert self.systemComponentSourceNameUpdated.targetComponentName == source.componentName
        assert self.systemComponentSourceNameUpdated.targetComponentType == source.componentType
        assert self.systemComponentSourceNameUpdated.targetSystemId == source.systemId

        assert self.systemComponentSourceNameUpdated.treat() == True
        assert self.systemComponentSourceNameUpdated.processed == True
        assert self.systemComponentSourceNameUpdated.untreat() == True
        assert self.systemComponentSourceNameUpdated.processed == False

        assert self.systemComponentSourceNameUpdated.lock() == True
        assert self.systemComponentSourceNameUpdated.set_target_from_instance(source) == False
        assert self.systemComponentSourceNameUpdated.update({"targetId": 1}) == False
        assert self.systemComponentSourceNameUpdated.unlock() == True
        assert self.systemComponentSourceNameUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentSourceNameUpdated
        except SystemComponentSourceNameUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentMetadataEvent):
            raise self.systemComponentSourceNameUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentSourceNameUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise self.systemComponentSourceNameUpdated
        with self.assertRaises(ClassEvent):
            raise self.systemComponentSourceNameUpdated
        with self.assertRaises(Event):
            raise self.systemComponentSourceNameUpdated
        with self.assertRaises(Exception):
            raise self.systemComponentSourceNameUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentSourceNameUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentSourceNameUpdated.__init_from_bytes__(received.to_bytes())
                received = SystemComponentSourceNameUpdated.__init_from_json__(received.to_json())

        assert received == self.systemComponentSourceNameUpdated
        assert received.checksum == self.systemComponentSourceNameUpdated.checksum
        assert received.modifiedKeys == ["description"]
        assert received.metadataField == "description"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentSourceNameUpdated(readOnly=False)
        assert target.from_bytes(self.systemComponentSourceNameUpdated.to_bytes()) == True
        assert target == self.systemComponentSourceNameUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentSourceNameUpdated.to_dict()

        for key, alteredValue in [
            ("modifiedKeys", ["tags"]),
            ("metadataField", "tags"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentSourceNameUpdated = SystemComponentSourceNameUpdated(readOnly=False)
            assert alteredSystemComponentSourceNameUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentSourceNameUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentSourceNameUpdated.clone(readOnly=False)
        assert clone != self.systemComponentSourceNameUpdated

        clone._uuid = self.systemComponentSourceNameUpdated.uuid
        clone._instantiationDatetime = self.systemComponentSourceNameUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentSourceNameUpdated.lastModificationDatetime
        assert clone == self.systemComponentSourceNameUpdated
        assert self.systemComponentSourceNameUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentSourceNameUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentSourceNameUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentSourceNameUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentSourceNameUpdated.to_dict()) == True
        assert target.checksum == self.systemComponentSourceNameUpdated.checksum
