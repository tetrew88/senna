"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentUpdated import *

class Test_systemComponentUpdated_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentUpdated

            attribute:
                systemComponentUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentUpdated(self, readOnly: bool = False):
        return SystemComponentUpdated(
            id=1,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentUpdated",
            event="system component updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentUpdated",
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
            self.systemComponentUpdated = self.build_systemComponentUpdated()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentUpdated.set_target_from_instance(source) == True
        assert self.systemComponentUpdated.targetId == 55
        assert self.systemComponentUpdated.targetClassUuid == source.uuid
        assert self.systemComponentUpdated.targetComponentName == source.componentName
        assert self.systemComponentUpdated.targetComponentType == source.componentType
        assert self.systemComponentUpdated.targetSystemId == source.systemId

        assert self.systemComponentUpdated.treat() == True
        assert self.systemComponentUpdated.processed == True
        assert self.systemComponentUpdated.untreat() == True
        assert self.systemComponentUpdated.processed == False

        assert self.systemComponentUpdated.lock() == True
        assert self.systemComponentUpdated.set_target_from_instance(source) == False
        assert self.systemComponentUpdated.update({"targetId": 1}) == False
        assert self.systemComponentUpdated.unlock() == True
        assert self.systemComponentUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentUpdated
        except SystemComponentUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.systemComponentUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemComponentUpdated
        with self.assertRaises(ClassEvent):
            raise self.systemComponentUpdated
        with self.assertRaises(Event):
            raise self.systemComponentUpdated
        with self.assertRaises(Exception):
            raise self.systemComponentUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentUpdated.__init_from_bytes__(received.to_bytes())
                received = SystemComponentUpdated.__init_from_json__(received.to_json())

        assert received == self.systemComponentUpdated
        assert received.checksum == self.systemComponentUpdated.checksum
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentUpdated(readOnly=False)
        assert target.from_bytes(self.systemComponentUpdated.to_bytes()) == True
        assert target == self.systemComponentUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentUpdated.to_dict()

        for key, alteredValue in [
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentUpdated = SystemComponentUpdated(readOnly=False)
            assert alteredSystemComponentUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentUpdated.clone(readOnly=False)
        assert clone != self.systemComponentUpdated

        clone._uuid = self.systemComponentUpdated.uuid
        clone._instantiationDatetime = self.systemComponentUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentUpdated.lastModificationDatetime
        assert clone == self.systemComponentUpdated
        assert self.systemComponentUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentUpdated.to_dict()) == True
        assert target.checksum == self.systemComponentUpdated.checksum
