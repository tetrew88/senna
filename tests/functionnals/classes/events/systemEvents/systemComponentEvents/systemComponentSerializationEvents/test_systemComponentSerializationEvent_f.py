"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentSerializationEvents.systemComponentSerializationEvent import *

class Test_systemComponentSerializationEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentSerializationEvent

            attribute:
                systemComponentSerializationEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentSerializationEvent(self, readOnly: bool = False):
        return SystemComponentSerializationEvent(
            id=1,
            serializationFormat="json",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentSerializationEvent",
            event="system component serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentSerializationEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentSerializationEvent",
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
            self.systemComponentSerializationEvent = self.build_systemComponentSerializationEvent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentSerializationEvent.set_target_from_instance(source) == True
        assert self.systemComponentSerializationEvent.targetId == 55
        assert self.systemComponentSerializationEvent.targetClassUuid == source.uuid
        assert self.systemComponentSerializationEvent.targetComponentName == source.componentName
        assert self.systemComponentSerializationEvent.targetComponentType == source.componentType
        assert self.systemComponentSerializationEvent.targetSystemId == source.systemId

        assert self.systemComponentSerializationEvent.treat() == True
        assert self.systemComponentSerializationEvent.processed == True
        assert self.systemComponentSerializationEvent.untreat() == True
        assert self.systemComponentSerializationEvent.processed == False

        assert self.systemComponentSerializationEvent.lock() == True
        assert self.systemComponentSerializationEvent.set_target_from_instance(source) == False
        assert self.systemComponentSerializationEvent.update({"targetId": 1}) == False
        assert self.systemComponentSerializationEvent.unlock() == True
        assert self.systemComponentSerializationEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentSerializationEvent
        except SystemComponentSerializationEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentSerializationEvent
        with self.assertRaises(ClassSerializationEvent):
            raise self.systemComponentSerializationEvent
        with self.assertRaises(ClassEvent):
            raise self.systemComponentSerializationEvent
        with self.assertRaises(Event):
            raise self.systemComponentSerializationEvent
        with self.assertRaises(Exception):
            raise self.systemComponentSerializationEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentSerializationEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentSerializationEvent.__init_from_bytes__(received.to_bytes())
                received = SystemComponentSerializationEvent.__init_from_json__(received.to_json())

        assert received == self.systemComponentSerializationEvent
        assert received.checksum == self.systemComponentSerializationEvent.checksum
        assert received.serializationFormat == "json"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentSerializationEvent(readOnly=False)
        assert target.from_bytes(self.systemComponentSerializationEvent.to_bytes()) == True
        assert target == self.systemComponentSerializationEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentSerializationEvent.to_dict()

        for key, alteredValue in [
            ("serializationFormat", "bytes"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentSerializationEvent = SystemComponentSerializationEvent(readOnly=False)
            assert alteredSystemComponentSerializationEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentSerializationEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentSerializationEvent.clone(readOnly=False)
        assert clone != self.systemComponentSerializationEvent

        clone._uuid = self.systemComponentSerializationEvent.uuid
        clone._instantiationDatetime = self.systemComponentSerializationEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentSerializationEvent.lastModificationDatetime
        assert clone == self.systemComponentSerializationEvent
        assert self.systemComponentSerializationEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentSerializationEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentSerializationEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentSerializationEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentSerializationEvent.to_dict()) == True
        assert target.checksum == self.systemComponentSerializationEvent.checksum
