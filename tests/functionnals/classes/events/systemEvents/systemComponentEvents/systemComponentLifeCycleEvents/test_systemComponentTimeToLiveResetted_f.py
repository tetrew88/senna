"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentTimeToLiveResetted import *

class Test_systemComponentTimeToLiveResetted_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentTimeToLiveResetted

            attribute:
                systemComponentTimeToLiveResetted: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentTimeToLiveResetted(self, readOnly: bool = False):
        return SystemComponentTimeToLiveResetted(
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
            eventType="systemComponentTimeToLiveResetted",
            event="system component time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentTimeToLiveResetted",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentTimeToLiveResetted",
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
            self.systemComponentTimeToLiveResetted = self.build_systemComponentTimeToLiveResetted()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentTimeToLiveResetted.set_target_from_instance(source) == True
        assert self.systemComponentTimeToLiveResetted.targetId == 55
        assert self.systemComponentTimeToLiveResetted.targetClassUuid == source.uuid
        assert self.systemComponentTimeToLiveResetted.targetComponentName == source.componentName
        assert self.systemComponentTimeToLiveResetted.targetComponentType == source.componentType
        assert self.systemComponentTimeToLiveResetted.targetSystemId == source.systemId

        assert self.systemComponentTimeToLiveResetted.treat() == True
        assert self.systemComponentTimeToLiveResetted.processed == True
        assert self.systemComponentTimeToLiveResetted.untreat() == True
        assert self.systemComponentTimeToLiveResetted.processed == False

        assert self.systemComponentTimeToLiveResetted.lock() == True
        assert self.systemComponentTimeToLiveResetted.set_target_from_instance(source) == False
        assert self.systemComponentTimeToLiveResetted.update({"targetId": 1}) == False
        assert self.systemComponentTimeToLiveResetted.unlock() == True
        assert self.systemComponentTimeToLiveResetted.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentTimeToLiveResetted
        except SystemComponentTimeToLiveResetted as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentTimeToLiveUpdated):
            raise self.systemComponentTimeToLiveResetted
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.systemComponentTimeToLiveResetted
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentTimeToLiveResetted
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemComponentTimeToLiveResetted
        with self.assertRaises(ClassEvent):
            raise self.systemComponentTimeToLiveResetted
        with self.assertRaises(Event):
            raise self.systemComponentTimeToLiveResetted
        with self.assertRaises(Exception):
            raise self.systemComponentTimeToLiveResetted

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentTimeToLiveResetted

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentTimeToLiveResetted.__init_from_bytes__(received.to_bytes())
                received = SystemComponentTimeToLiveResetted.__init_from_json__(received.to_json())

        assert received == self.systemComponentTimeToLiveResetted
        assert received.checksum == self.systemComponentTimeToLiveResetted.checksum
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

        target = SystemComponentTimeToLiveResetted(readOnly=False)
        assert target.from_bytes(self.systemComponentTimeToLiveResetted.to_bytes()) == True
        assert target == self.systemComponentTimeToLiveResetted

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentTimeToLiveResetted.to_dict()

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
            alteredSystemComponentTimeToLiveResetted = SystemComponentTimeToLiveResetted(readOnly=False)
            assert alteredSystemComponentTimeToLiveResetted.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentTimeToLiveResetted.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentTimeToLiveResetted.clone(readOnly=False)
        assert clone != self.systemComponentTimeToLiveResetted

        clone._uuid = self.systemComponentTimeToLiveResetted.uuid
        clone._instantiationDatetime = self.systemComponentTimeToLiveResetted.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentTimeToLiveResetted.lastModificationDatetime
        assert clone == self.systemComponentTimeToLiveResetted
        assert self.systemComponentTimeToLiveResetted.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentTimeToLiveResetted.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentTimeToLiveResetted(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentTimeToLiveResetted.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentTimeToLiveResetted.to_dict()) == True
        assert target.checksum == self.systemComponentTimeToLiveResetted.checksum
