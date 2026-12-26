"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentEvent import *
from classes.systems.systemComponents.mainSystemComponent import *

class Test_systemComponentEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentEvent

            attribute:
                systemComponentEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
                main_version_of_the_class
    """

    def build_systemComponentEvent(self, readOnly: bool = False):
        return SystemComponentEvent(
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
            eventType="systemComponentEvent",
            event="system component event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentEvent",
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
            self.systemComponentEvent = self.build_systemComponentEvent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentEvent.set_target_from_instance(source) == True
        assert self.systemComponentEvent.targetId == 55
        assert self.systemComponentEvent.targetClassUuid == source.uuid
        assert self.systemComponentEvent.targetComponentName == source.componentName
        assert self.systemComponentEvent.targetComponentType == source.componentType
        assert self.systemComponentEvent.targetSystemId == source.systemId

        assert self.systemComponentEvent.treat() == True
        assert self.systemComponentEvent.processed == True
        assert self.systemComponentEvent.untreat() == True
        assert self.systemComponentEvent.processed == False

        assert self.systemComponentEvent.lock() == True
        assert self.systemComponentEvent.set_target_from_instance(source) == False
        assert self.systemComponentEvent.update({"targetId": 1}) == False
        assert self.systemComponentEvent.unlock() == True
        assert self.systemComponentEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentEvent
        except SystemComponentEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ClassEvent):
            raise self.systemComponentEvent
        with self.assertRaises(Event):
            raise self.systemComponentEvent
        with self.assertRaises(Exception):
            raise self.systemComponentEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentEvent.__init_from_bytes__(received.to_bytes())
                received = SystemComponentEvent.__init_from_json__(received.to_json())

        assert received == self.systemComponentEvent
        assert received.checksum == self.systemComponentEvent.checksum
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentEvent(readOnly=False)
        assert target.from_bytes(self.systemComponentEvent.to_bytes()) == True
        assert target == self.systemComponentEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentEvent.to_dict()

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
            alteredSystemComponentEvent = SystemComponentEvent(readOnly=False)
            assert alteredSystemComponentEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentEvent.clone(readOnly=False)
        assert clone != self.systemComponentEvent

        clone._uuid = self.systemComponentEvent.uuid
        clone._instantiationDatetime = self.systemComponentEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentEvent.lastModificationDatetime
        assert clone == self.systemComponentEvent
        assert self.systemComponentEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentEvent.to_dict()) == True
        assert target.checksum == self.systemComponentEvent.checksum

    def test_scenario_main_version_of_the_class(self):
        # the instance of the computer in progress can also be the target
        mainInstance = MainSystemComponent(id=70)
        assert self.systemComponentEvent.set_target_from_instance(mainInstance) == True
        assert self.systemComponentEvent.targetId == 70
        assert self.systemComponentEvent.targetClassName == "MainSystemComponent"
        assert self.systemComponentEvent.isConform == True
