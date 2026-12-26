"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentStateEvent import *

class Test_systemComponentStateEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentStateEvent

            attribute:
                systemComponentStateEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentStateEvent(self, readOnly: bool = False):
        return SystemComponentStateEvent(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentStateEvent",
            event="system component state event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentStateEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentStateEvent",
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
            self.systemComponentStateEvent = self.build_systemComponentStateEvent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentStateEvent.set_target_from_instance(source) == True
        assert self.systemComponentStateEvent.targetId == 55
        assert self.systemComponentStateEvent.targetClassUuid == source.uuid
        assert self.systemComponentStateEvent.targetComponentName == source.componentName
        assert self.systemComponentStateEvent.targetComponentType == source.componentType
        assert self.systemComponentStateEvent.targetSystemId == source.systemId

        assert self.systemComponentStateEvent.treat() == True
        assert self.systemComponentStateEvent.processed == True
        assert self.systemComponentStateEvent.untreat() == True
        assert self.systemComponentStateEvent.processed == False

        assert self.systemComponentStateEvent.lock() == True
        assert self.systemComponentStateEvent.set_target_from_instance(source) == False
        assert self.systemComponentStateEvent.update({"targetId": 1}) == False
        assert self.systemComponentStateEvent.unlock() == True
        assert self.systemComponentStateEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentStateEvent
        except SystemComponentStateEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentStateEvent
        with self.assertRaises(ClassStateEvent):
            raise self.systemComponentStateEvent
        with self.assertRaises(ClassEvent):
            raise self.systemComponentStateEvent
        with self.assertRaises(Event):
            raise self.systemComponentStateEvent
        with self.assertRaises(Exception):
            raise self.systemComponentStateEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentStateEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentStateEvent.__init_from_bytes__(received.to_bytes())
                received = SystemComponentStateEvent.__init_from_json__(received.to_json())

        assert received == self.systemComponentStateEvent
        assert received.checksum == self.systemComponentStateEvent.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentStateEvent(readOnly=False)
        assert target.from_bytes(self.systemComponentStateEvent.to_bytes()) == True
        assert target == self.systemComponentStateEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentStateEvent.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentStateEvent = SystemComponentStateEvent(readOnly=False)
            assert alteredSystemComponentStateEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentStateEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentStateEvent.clone(readOnly=False)
        assert clone != self.systemComponentStateEvent

        clone._uuid = self.systemComponentStateEvent.uuid
        clone._instantiationDatetime = self.systemComponentStateEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentStateEvent.lastModificationDatetime
        assert clone == self.systemComponentStateEvent
        assert self.systemComponentStateEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentStateEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentStateEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentStateEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentStateEvent.to_dict()) == True
        assert target.checksum == self.systemComponentStateEvent.checksum
