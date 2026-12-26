"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentCloned import *

class Test_systemComponentCloned_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentCloned

            attribute:
                systemComponentCloned: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentCloned(self, readOnly: bool = False):
        return SystemComponentCloned(
            id=1,
            cloneId=60,
            cloneUuid="test-clone-uuid",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentCloned",
            event="system component cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentCloned",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentCloned",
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
            self.systemComponentCloned = self.build_systemComponentCloned()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentCloned.set_target_from_instance(source) == True
        assert self.systemComponentCloned.targetId == 55
        assert self.systemComponentCloned.targetClassUuid == source.uuid
        assert self.systemComponentCloned.targetComponentName == source.componentName
        assert self.systemComponentCloned.targetComponentType == source.componentType
        assert self.systemComponentCloned.targetSystemId == source.systemId

        assert self.systemComponentCloned.treat() == True
        assert self.systemComponentCloned.processed == True
        assert self.systemComponentCloned.untreat() == True
        assert self.systemComponentCloned.processed == False

        assert self.systemComponentCloned.lock() == True
        assert self.systemComponentCloned.set_target_from_instance(source) == False
        assert self.systemComponentCloned.update({"targetId": 1}) == False
        assert self.systemComponentCloned.unlock() == True
        assert self.systemComponentCloned.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentCloned
        except SystemComponentCloned as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.systemComponentCloned
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemComponentCloned
        with self.assertRaises(ClassEvent):
            raise self.systemComponentCloned
        with self.assertRaises(Event):
            raise self.systemComponentCloned
        with self.assertRaises(Exception):
            raise self.systemComponentCloned

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentCloned

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentCloned.__init_from_bytes__(received.to_bytes())
                received = SystemComponentCloned.__init_from_json__(received.to_json())

        assert received == self.systemComponentCloned
        assert received.checksum == self.systemComponentCloned.checksum
        assert received.cloneId == 60
        assert received.cloneUuid == "test-clone-uuid"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentCloned(readOnly=False)
        assert target.from_bytes(self.systemComponentCloned.to_bytes()) == True
        assert target == self.systemComponentCloned

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentCloned.to_dict()

        for key, alteredValue in [
            ("cloneId", 61),
            ("cloneUuid", "new-clone-uuid"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentCloned = SystemComponentCloned(readOnly=False)
            assert alteredSystemComponentCloned.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentCloned.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentCloned.clone(readOnly=False)
        assert clone != self.systemComponentCloned

        clone._uuid = self.systemComponentCloned.uuid
        clone._instantiationDatetime = self.systemComponentCloned.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentCloned.lastModificationDatetime
        assert clone == self.systemComponentCloned
        assert self.systemComponentCloned.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentCloned.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentCloned(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentCloned.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentCloned.to_dict()) == True
        assert target.checksum == self.systemComponentCloned.checksum
