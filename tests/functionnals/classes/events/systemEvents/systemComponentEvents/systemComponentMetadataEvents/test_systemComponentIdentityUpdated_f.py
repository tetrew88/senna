"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentIdentityUpdated import *

class Test_systemComponentIdentityUpdated_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentIdentityUpdated

            attribute:
                systemComponentIdentityUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentIdentityUpdated(self, readOnly: bool = False):
        return SystemComponentIdentityUpdated(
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
            eventType="systemComponentIdentityUpdated",
            event="system component identity updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentIdentityUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentIdentityUpdated",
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
            self.systemComponentIdentityUpdated = self.build_systemComponentIdentityUpdated()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentIdentityUpdated.set_target_from_instance(source) == True
        assert self.systemComponentIdentityUpdated.targetId == 55
        assert self.systemComponentIdentityUpdated.targetClassUuid == source.uuid
        assert self.systemComponentIdentityUpdated.targetComponentName == source.componentName
        assert self.systemComponentIdentityUpdated.targetComponentType == source.componentType
        assert self.systemComponentIdentityUpdated.targetSystemId == source.systemId

        assert self.systemComponentIdentityUpdated.treat() == True
        assert self.systemComponentIdentityUpdated.processed == True
        assert self.systemComponentIdentityUpdated.untreat() == True
        assert self.systemComponentIdentityUpdated.processed == False

        assert self.systemComponentIdentityUpdated.lock() == True
        assert self.systemComponentIdentityUpdated.set_target_from_instance(source) == False
        assert self.systemComponentIdentityUpdated.update({"targetId": 1}) == False
        assert self.systemComponentIdentityUpdated.unlock() == True
        assert self.systemComponentIdentityUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentIdentityUpdated
        except SystemComponentIdentityUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentMetadataEvent):
            raise self.systemComponentIdentityUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentIdentityUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise self.systemComponentIdentityUpdated
        with self.assertRaises(ClassEvent):
            raise self.systemComponentIdentityUpdated
        with self.assertRaises(Event):
            raise self.systemComponentIdentityUpdated
        with self.assertRaises(Exception):
            raise self.systemComponentIdentityUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentIdentityUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentIdentityUpdated.__init_from_bytes__(received.to_bytes())
                received = SystemComponentIdentityUpdated.__init_from_json__(received.to_json())

        assert received == self.systemComponentIdentityUpdated
        assert received.checksum == self.systemComponentIdentityUpdated.checksum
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

        target = SystemComponentIdentityUpdated(readOnly=False)
        assert target.from_bytes(self.systemComponentIdentityUpdated.to_bytes()) == True
        assert target == self.systemComponentIdentityUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentIdentityUpdated.to_dict()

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
            alteredSystemComponentIdentityUpdated = SystemComponentIdentityUpdated(readOnly=False)
            assert alteredSystemComponentIdentityUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentIdentityUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentIdentityUpdated.clone(readOnly=False)
        assert clone != self.systemComponentIdentityUpdated

        clone._uuid = self.systemComponentIdentityUpdated.uuid
        clone._instantiationDatetime = self.systemComponentIdentityUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentIdentityUpdated.lastModificationDatetime
        assert clone == self.systemComponentIdentityUpdated
        assert self.systemComponentIdentityUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentIdentityUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentIdentityUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentIdentityUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentIdentityUpdated.to_dict()) == True
        assert target.checksum == self.systemComponentIdentityUpdated.checksum
