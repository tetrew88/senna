"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemStateEvent import *

class Test_operatingSystemStateEvent_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemStateEvent

            attribute:
                operatingSystemStateEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemStateEvent(self, readOnly: bool = False):
        return OperatingSystemStateEvent(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="operatingSystemStateEvent",
            event="operating system state event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemStateEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemStateEvent",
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
            self.operatingSystemStateEvent = self.build_operatingSystemStateEvent()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemStateEvent.set_target_from_instance(source) == True
        assert self.operatingSystemStateEvent.targetId == 55
        assert self.operatingSystemStateEvent.targetClassUuid == source.uuid
        assert self.operatingSystemStateEvent.targetComponentName == source.componentName
        assert self.operatingSystemStateEvent.targetComponentType == source.componentType
        assert self.operatingSystemStateEvent.targetSystemId == source.systemId
        assert self.operatingSystemStateEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemStateEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemStateEvent.treat() == True
        assert self.operatingSystemStateEvent.processed == True
        assert self.operatingSystemStateEvent.untreat() == True
        assert self.operatingSystemStateEvent.processed == False

        assert self.operatingSystemStateEvent.lock() == True
        assert self.operatingSystemStateEvent.set_target_from_instance(source) == False
        assert self.operatingSystemStateEvent.update({"targetId": 1}) == False
        assert self.operatingSystemStateEvent.unlock() == True
        assert self.operatingSystemStateEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemStateEvent
        except OperatingSystemStateEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemStateEvent
        with self.assertRaises(SystemComponentStateEvent):
            raise self.operatingSystemStateEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemStateEvent
        with self.assertRaises(ClassStateEvent):
            raise self.operatingSystemStateEvent
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemStateEvent
        with self.assertRaises(Event):
            raise self.operatingSystemStateEvent
        with self.assertRaises(Exception):
            raise self.operatingSystemStateEvent

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemStateEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemStateEvent.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemStateEvent.__init_from_json__(received.to_json())

        assert received == self.operatingSystemStateEvent
        assert received.checksum == self.operatingSystemStateEvent.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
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

        target = OperatingSystemStateEvent(readOnly=False)
        assert target.from_bytes(self.operatingSystemStateEvent.to_bytes()) == True
        assert target == self.operatingSystemStateEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemStateEvent.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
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
            alteredOperatingSystemStateEvent = OperatingSystemStateEvent(readOnly=False)
            assert alteredOperatingSystemStateEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemStateEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemStateEvent.clone(readOnly=False)
        assert clone != self.operatingSystemStateEvent

        clone._uuid = self.operatingSystemStateEvent.uuid
        clone._instantiationDatetime = self.operatingSystemStateEvent.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemStateEvent.lastModificationDatetime
        assert clone == self.operatingSystemStateEvent
        assert self.operatingSystemStateEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemStateEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemStateEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemStateEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemStateEvent.to_dict()) == True
        assert target.checksum == self.operatingSystemStateEvent.checksum
