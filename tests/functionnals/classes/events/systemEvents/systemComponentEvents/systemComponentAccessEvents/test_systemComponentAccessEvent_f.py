"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentAccessEvents.systemComponentAccessEvent import *

class Test_systemComponentAccessEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentAccessEvent

            attribute:
                systemComponentAccessEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentAccessEvent(self, readOnly: bool = False):
        return SystemComponentAccessEvent(
            id=1,
            accessorName="test user",
            accessType="read",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentAccessEvent",
            event="system component access event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentAccessEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentAccessEvent",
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
            self.systemComponentAccessEvent = self.build_systemComponentAccessEvent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentAccessEvent.set_target_from_instance(source) == True
        assert self.systemComponentAccessEvent.targetId == 55
        assert self.systemComponentAccessEvent.targetClassUuid == source.uuid
        assert self.systemComponentAccessEvent.targetComponentName == source.componentName
        assert self.systemComponentAccessEvent.targetComponentType == source.componentType
        assert self.systemComponentAccessEvent.targetSystemId == source.systemId

        assert self.systemComponentAccessEvent.treat() == True
        assert self.systemComponentAccessEvent.processed == True
        assert self.systemComponentAccessEvent.untreat() == True
        assert self.systemComponentAccessEvent.processed == False

        assert self.systemComponentAccessEvent.lock() == True
        assert self.systemComponentAccessEvent.set_target_from_instance(source) == False
        assert self.systemComponentAccessEvent.update({"targetId": 1}) == False
        assert self.systemComponentAccessEvent.unlock() == True
        assert self.systemComponentAccessEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentAccessEvent
        except SystemComponentAccessEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentAccessEvent
        with self.assertRaises(ClassAccessEvent):
            raise self.systemComponentAccessEvent
        with self.assertRaises(ClassEvent):
            raise self.systemComponentAccessEvent
        with self.assertRaises(Event):
            raise self.systemComponentAccessEvent
        with self.assertRaises(Exception):
            raise self.systemComponentAccessEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentAccessEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentAccessEvent.__init_from_bytes__(received.to_bytes())
                received = SystemComponentAccessEvent.__init_from_json__(received.to_json())

        assert received == self.systemComponentAccessEvent
        assert received.checksum == self.systemComponentAccessEvent.checksum
        assert received.accessorName == "test user"
        assert received.accessType == "read"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentAccessEvent(readOnly=False)
        assert target.from_bytes(self.systemComponentAccessEvent.to_bytes()) == True
        assert target == self.systemComponentAccessEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentAccessEvent.to_dict()

        for key, alteredValue in [
            ("accessorName", "new user"),
            ("accessType", "write"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentAccessEvent = SystemComponentAccessEvent(readOnly=False)
            assert alteredSystemComponentAccessEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentAccessEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentAccessEvent.clone(readOnly=False)
        assert clone != self.systemComponentAccessEvent

        clone._uuid = self.systemComponentAccessEvent.uuid
        clone._instantiationDatetime = self.systemComponentAccessEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentAccessEvent.lastModificationDatetime
        assert clone == self.systemComponentAccessEvent
        assert self.systemComponentAccessEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentAccessEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentAccessEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentAccessEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentAccessEvent.to_dict()) == True
        assert target.checksum == self.systemComponentAccessEvent.checksum
