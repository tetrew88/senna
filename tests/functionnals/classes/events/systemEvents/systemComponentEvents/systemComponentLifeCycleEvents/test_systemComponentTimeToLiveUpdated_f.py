"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentTimeToLiveUpdated import *

class Test_systemComponentTimeToLiveUpdated_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentTimeToLiveUpdated

            attribute:
                systemComponentTimeToLiveUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentTimeToLiveUpdated(self, readOnly: bool = False):
        return SystemComponentTimeToLiveUpdated(
            id=1,
            oldTimeToLive=10,
            newTimeToLive=30,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentTimeToLiveUpdated",
            event="system component time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentTimeToLiveUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentTimeToLiveUpdated",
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
            self.systemComponentTimeToLiveUpdated = self.build_systemComponentTimeToLiveUpdated()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentTimeToLiveUpdated.set_target_from_instance(source) == True
        assert self.systemComponentTimeToLiveUpdated.targetId == 55
        assert self.systemComponentTimeToLiveUpdated.targetClassUuid == source.uuid
        assert self.systemComponentTimeToLiveUpdated.targetComponentName == source.componentName
        assert self.systemComponentTimeToLiveUpdated.targetComponentType == source.componentType
        assert self.systemComponentTimeToLiveUpdated.targetSystemId == source.systemId

        assert self.systemComponentTimeToLiveUpdated.treat() == True
        assert self.systemComponentTimeToLiveUpdated.processed == True
        assert self.systemComponentTimeToLiveUpdated.untreat() == True
        assert self.systemComponentTimeToLiveUpdated.processed == False

        assert self.systemComponentTimeToLiveUpdated.lock() == True
        assert self.systemComponentTimeToLiveUpdated.set_target_from_instance(source) == False
        assert self.systemComponentTimeToLiveUpdated.update({"targetId": 1}) == False
        assert self.systemComponentTimeToLiveUpdated.unlock() == True
        assert self.systemComponentTimeToLiveUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentTimeToLiveUpdated
        except SystemComponentTimeToLiveUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.systemComponentTimeToLiveUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentTimeToLiveUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemComponentTimeToLiveUpdated
        with self.assertRaises(ClassEvent):
            raise self.systemComponentTimeToLiveUpdated
        with self.assertRaises(Event):
            raise self.systemComponentTimeToLiveUpdated
        with self.assertRaises(Exception):
            raise self.systemComponentTimeToLiveUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentTimeToLiveUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentTimeToLiveUpdated.__init_from_bytes__(received.to_bytes())
                received = SystemComponentTimeToLiveUpdated.__init_from_json__(received.to_json())

        assert received == self.systemComponentTimeToLiveUpdated
        assert received.checksum == self.systemComponentTimeToLiveUpdated.checksum
        assert received.oldTimeToLive == 10
        assert received.newTimeToLive == 30
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentTimeToLiveUpdated(readOnly=False)
        assert target.from_bytes(self.systemComponentTimeToLiveUpdated.to_bytes()) == True
        assert target == self.systemComponentTimeToLiveUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentTimeToLiveUpdated.to_dict()

        for key, alteredValue in [
            ("oldTimeToLive", 20),
            ("newTimeToLive", 40),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentTimeToLiveUpdated = SystemComponentTimeToLiveUpdated(readOnly=False)
            assert alteredSystemComponentTimeToLiveUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentTimeToLiveUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentTimeToLiveUpdated.clone(readOnly=False)
        assert clone != self.systemComponentTimeToLiveUpdated

        clone._uuid = self.systemComponentTimeToLiveUpdated.uuid
        clone._instantiationDatetime = self.systemComponentTimeToLiveUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentTimeToLiveUpdated.lastModificationDatetime
        assert clone == self.systemComponentTimeToLiveUpdated
        assert self.systemComponentTimeToLiveUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentTimeToLiveUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentTimeToLiveUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentTimeToLiveUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentTimeToLiveUpdated.to_dict()) == True
        assert target.checksum == self.systemComponentTimeToLiveUpdated.checksum
