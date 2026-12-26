"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentExtraDataUpdated import *

class Test_systemComponentExtraDataUpdated_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentExtraDataUpdated

            attribute:
                systemComponentExtraDataUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentExtraDataUpdated(self, readOnly: bool = False):
        return SystemComponentExtraDataUpdated(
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
            eventType="systemComponentExtraDataUpdated",
            event="system component extra data updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentExtraDataUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentExtraDataUpdated",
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
            self.systemComponentExtraDataUpdated = self.build_systemComponentExtraDataUpdated()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentExtraDataUpdated.set_target_from_instance(source) == True
        assert self.systemComponentExtraDataUpdated.targetId == 55
        assert self.systemComponentExtraDataUpdated.targetClassUuid == source.uuid
        assert self.systemComponentExtraDataUpdated.targetComponentName == source.componentName
        assert self.systemComponentExtraDataUpdated.targetComponentType == source.componentType
        assert self.systemComponentExtraDataUpdated.targetSystemId == source.systemId

        assert self.systemComponentExtraDataUpdated.treat() == True
        assert self.systemComponentExtraDataUpdated.processed == True
        assert self.systemComponentExtraDataUpdated.untreat() == True
        assert self.systemComponentExtraDataUpdated.processed == False

        assert self.systemComponentExtraDataUpdated.lock() == True
        assert self.systemComponentExtraDataUpdated.set_target_from_instance(source) == False
        assert self.systemComponentExtraDataUpdated.update({"targetId": 1}) == False
        assert self.systemComponentExtraDataUpdated.unlock() == True
        assert self.systemComponentExtraDataUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentExtraDataUpdated
        except SystemComponentExtraDataUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentMetadataEvent):
            raise self.systemComponentExtraDataUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentExtraDataUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise self.systemComponentExtraDataUpdated
        with self.assertRaises(ClassEvent):
            raise self.systemComponentExtraDataUpdated
        with self.assertRaises(Event):
            raise self.systemComponentExtraDataUpdated
        with self.assertRaises(Exception):
            raise self.systemComponentExtraDataUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentExtraDataUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentExtraDataUpdated.__init_from_bytes__(received.to_bytes())
                received = SystemComponentExtraDataUpdated.__init_from_json__(received.to_json())

        assert received == self.systemComponentExtraDataUpdated
        assert received.checksum == self.systemComponentExtraDataUpdated.checksum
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

        target = SystemComponentExtraDataUpdated(readOnly=False)
        assert target.from_bytes(self.systemComponentExtraDataUpdated.to_bytes()) == True
        assert target == self.systemComponentExtraDataUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentExtraDataUpdated.to_dict()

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
            alteredSystemComponentExtraDataUpdated = SystemComponentExtraDataUpdated(readOnly=False)
            assert alteredSystemComponentExtraDataUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentExtraDataUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentExtraDataUpdated.clone(readOnly=False)
        assert clone != self.systemComponentExtraDataUpdated

        clone._uuid = self.systemComponentExtraDataUpdated.uuid
        clone._instantiationDatetime = self.systemComponentExtraDataUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentExtraDataUpdated.lastModificationDatetime
        assert clone == self.systemComponentExtraDataUpdated
        assert self.systemComponentExtraDataUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentExtraDataUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentExtraDataUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentExtraDataUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentExtraDataUpdated.to_dict()) == True
        assert target.checksum == self.systemComponentExtraDataUpdated.checksum
