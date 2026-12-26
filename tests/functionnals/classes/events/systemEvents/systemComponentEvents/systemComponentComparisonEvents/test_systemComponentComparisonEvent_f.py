"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentComparisonEvents.systemComponentComparisonEvent import *

class Test_systemComponentComparisonEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentComparisonEvent

            attribute:
                systemComponentComparisonEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentComparisonEvent(self, readOnly: bool = False):
        return SystemComponentComparisonEvent(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentComparisonEvent",
            event="system component comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentComparisonEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentComparisonEvent",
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
            self.systemComponentComparisonEvent = self.build_systemComponentComparisonEvent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentComparisonEvent.set_target_from_instance(source) == True
        assert self.systemComponentComparisonEvent.targetId == 55
        assert self.systemComponentComparisonEvent.targetClassUuid == source.uuid
        assert self.systemComponentComparisonEvent.targetComponentName == source.componentName
        assert self.systemComponentComparisonEvent.targetComponentType == source.componentType
        assert self.systemComponentComparisonEvent.targetSystemId == source.systemId

        assert self.systemComponentComparisonEvent.treat() == True
        assert self.systemComponentComparisonEvent.processed == True
        assert self.systemComponentComparisonEvent.untreat() == True
        assert self.systemComponentComparisonEvent.processed == False

        assert self.systemComponentComparisonEvent.lock() == True
        assert self.systemComponentComparisonEvent.set_target_from_instance(source) == False
        assert self.systemComponentComparisonEvent.update({"targetId": 1}) == False
        assert self.systemComponentComparisonEvent.unlock() == True
        assert self.systemComponentComparisonEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentComparisonEvent
        except SystemComponentComparisonEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentComparisonEvent
        with self.assertRaises(ClassComparisonEvent):
            raise self.systemComponentComparisonEvent
        with self.assertRaises(ClassEvent):
            raise self.systemComponentComparisonEvent
        with self.assertRaises(Event):
            raise self.systemComponentComparisonEvent
        with self.assertRaises(Exception):
            raise self.systemComponentComparisonEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentComparisonEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentComparisonEvent.__init_from_bytes__(received.to_bytes())
                received = SystemComponentComparisonEvent.__init_from_json__(received.to_json())

        assert received == self.systemComponentComparisonEvent
        assert received.checksum == self.systemComponentComparisonEvent.checksum
        assert received.comparedId == 50
        assert received.comparedClassUuid == "test-compared-uuid"
        assert received.comparedClassName == "TestCompared"
        assert received.comparedClassId == 14
        assert received.comparedClassCode == 320
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentComparisonEvent(readOnly=False)
        assert target.from_bytes(self.systemComponentComparisonEvent.to_bytes()) == True
        assert target == self.systemComponentComparisonEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentComparisonEvent.to_dict()

        for key, alteredValue in [
            ("comparedId", 51),
            ("comparedClassUuid", "new-compared-uuid"),
            ("comparedClassName", "NewCompared"),
            ("comparedClassId", 15),
            ("comparedClassCode", 321),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentComparisonEvent = SystemComponentComparisonEvent(readOnly=False)
            assert alteredSystemComponentComparisonEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentComparisonEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentComparisonEvent.clone(readOnly=False)
        assert clone != self.systemComponentComparisonEvent

        clone._uuid = self.systemComponentComparisonEvent.uuid
        clone._instantiationDatetime = self.systemComponentComparisonEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentComparisonEvent.lastModificationDatetime
        assert clone == self.systemComponentComparisonEvent
        assert self.systemComponentComparisonEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentComparisonEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentComparisonEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentComparisonEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentComparisonEvent.to_dict()) == True
        assert target.checksum == self.systemComponentComparisonEvent.checksum
