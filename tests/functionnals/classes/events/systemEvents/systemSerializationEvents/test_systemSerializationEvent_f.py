"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemSerializationEvents.systemSerializationEvent import *

class Test_systemSerializationEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemSerializationEvent

            attribute:
                systemSerializationEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemSerializationEvent(self, readOnly: bool = False):
        return SystemSerializationEvent(
            id=1,
            serializationFormat="json",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemSerializationEvent",
            event="system serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemSerializationEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemSerializationEvent",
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
            self.systemSerializationEvent = self.build_systemSerializationEvent()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemSerializationEvent.set_target_from_instance(source) == True
        assert self.systemSerializationEvent.targetId == 55
        assert self.systemSerializationEvent.targetClassUuid == source.uuid
        assert self.systemSerializationEvent.targetSystemName == source.systemName
        assert self.systemSerializationEvent.targetSystemMachine == source.systemMachine
        assert self.systemSerializationEvent.targetSystemComponentCount == 1

        assert self.systemSerializationEvent.treat() == True
        assert self.systemSerializationEvent.processed == True
        assert self.systemSerializationEvent.untreat() == True
        assert self.systemSerializationEvent.processed == False

        assert self.systemSerializationEvent.lock() == True
        assert self.systemSerializationEvent.set_target_from_instance(source) == False
        assert self.systemSerializationEvent.update({"targetId": 1}) == False
        assert self.systemSerializationEvent.unlock() == True
        assert self.systemSerializationEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemSerializationEvent
        except SystemSerializationEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemEvent):
            raise self.systemSerializationEvent
        with self.assertRaises(ClassSerializationEvent):
            raise self.systemSerializationEvent
        with self.assertRaises(ClassEvent):
            raise self.systemSerializationEvent
        with self.assertRaises(Event):
            raise self.systemSerializationEvent
        with self.assertRaises(Exception):
            raise self.systemSerializationEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemSerializationEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemSerializationEvent.__init_from_bytes__(received.to_bytes())
                received = SystemSerializationEvent.__init_from_json__(received.to_json())

        assert received == self.systemSerializationEvent
        assert received.checksum == self.systemSerializationEvent.checksum
        assert received.serializationFormat == "json"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemSerializationEvent(readOnly=False)
        assert target.from_bytes(self.systemSerializationEvent.to_bytes()) == True
        assert target == self.systemSerializationEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemSerializationEvent.to_dict()

        for key, alteredValue in [
            ("serializationFormat", "bytes"),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemSerializationEvent = SystemSerializationEvent(readOnly=False)
            assert alteredSystemSerializationEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemSerializationEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemSerializationEvent.clone(readOnly=False)
        assert clone != self.systemSerializationEvent

        clone._uuid = self.systemSerializationEvent.uuid
        clone._instantiationDatetime = self.systemSerializationEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemSerializationEvent.lastModificationDatetime
        assert clone == self.systemSerializationEvent
        assert self.systemSerializationEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemSerializationEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemSerializationEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemSerializationEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemSerializationEvent.to_dict()) == True
        assert target.checksum == self.systemSerializationEvent.checksum
