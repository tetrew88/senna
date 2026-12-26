"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemLifeCycleEvent import *

class Test_operatingSystemLifeCycleEvent_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemLifeCycleEvent

            attribute:
                operatingSystemLifeCycleEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemLifeCycleEvent(self, readOnly: bool = False):
        return OperatingSystemLifeCycleEvent(
            id=1,
            targetOperatingSystemRelease="11",
            targetOperatingSystemVersion="10.0.26100",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="operatingSystemLifeCycleEvent",
            event="operating system life cycle event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemLifeCycleEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemLifeCycleEvent",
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
            self.operatingSystemLifeCycleEvent = self.build_operatingSystemLifeCycleEvent()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemLifeCycleEvent.set_target_from_instance(source) == True
        assert self.operatingSystemLifeCycleEvent.targetId == 55
        assert self.operatingSystemLifeCycleEvent.targetClassUuid == source.uuid
        assert self.operatingSystemLifeCycleEvent.targetComponentName == source.componentName
        assert self.operatingSystemLifeCycleEvent.targetComponentType == source.componentType
        assert self.operatingSystemLifeCycleEvent.targetSystemId == source.systemId
        assert self.operatingSystemLifeCycleEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemLifeCycleEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemLifeCycleEvent.treat() == True
        assert self.operatingSystemLifeCycleEvent.processed == True
        assert self.operatingSystemLifeCycleEvent.untreat() == True
        assert self.operatingSystemLifeCycleEvent.processed == False

        assert self.operatingSystemLifeCycleEvent.lock() == True
        assert self.operatingSystemLifeCycleEvent.set_target_from_instance(source) == False
        assert self.operatingSystemLifeCycleEvent.update({"targetId": 1}) == False
        assert self.operatingSystemLifeCycleEvent.unlock() == True
        assert self.operatingSystemLifeCycleEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemLifeCycleEvent
        except OperatingSystemLifeCycleEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemLifeCycleEvent
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.operatingSystemLifeCycleEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemLifeCycleEvent
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.operatingSystemLifeCycleEvent
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemLifeCycleEvent
        with self.assertRaises(Event):
            raise self.operatingSystemLifeCycleEvent
        with self.assertRaises(Exception):
            raise self.operatingSystemLifeCycleEvent

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemLifeCycleEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemLifeCycleEvent.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemLifeCycleEvent.__init_from_json__(received.to_json())

        assert received == self.operatingSystemLifeCycleEvent
        assert received.checksum == self.operatingSystemLifeCycleEvent.checksum
        assert received.targetOperatingSystemRelease == "11"
        assert received.targetOperatingSystemVersion == "10.0.26100"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = OperatingSystemLifeCycleEvent(readOnly=False)
        assert target.from_bytes(self.operatingSystemLifeCycleEvent.to_bytes()) == True
        assert target == self.operatingSystemLifeCycleEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemLifeCycleEvent.to_dict()

        for key, alteredValue in [
            ("targetOperatingSystemRelease", "12"),
            ("targetOperatingSystemVersion", "12.0.1"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredOperatingSystemLifeCycleEvent = OperatingSystemLifeCycleEvent(readOnly=False)
            assert alteredOperatingSystemLifeCycleEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemLifeCycleEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemLifeCycleEvent.clone(readOnly=False)
        assert clone != self.operatingSystemLifeCycleEvent

        clone._uuid = self.operatingSystemLifeCycleEvent.uuid
        clone._instantiationDatetime = self.operatingSystemLifeCycleEvent.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemLifeCycleEvent.lastModificationDatetime
        assert clone == self.operatingSystemLifeCycleEvent
        assert self.operatingSystemLifeCycleEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemLifeCycleEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemLifeCycleEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemLifeCycleEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemLifeCycleEvent.to_dict()) == True
        assert target.checksum == self.operatingSystemLifeCycleEvent.checksum
