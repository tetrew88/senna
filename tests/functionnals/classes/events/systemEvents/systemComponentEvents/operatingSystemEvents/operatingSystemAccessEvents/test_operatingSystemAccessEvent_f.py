"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemAccessEvents.operatingSystemAccessEvent import *

class Test_operatingSystemAccessEvent_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemAccessEvent

            attribute:
                operatingSystemAccessEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemAccessEvent(self, readOnly: bool = False):
        return OperatingSystemAccessEvent(
            id=1,
            accessorName="test user",
            accessType="read",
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
            eventType="operatingSystemAccessEvent",
            event="operating system access event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemAccessEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemAccessEvent",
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
            self.operatingSystemAccessEvent = self.build_operatingSystemAccessEvent()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemAccessEvent.set_target_from_instance(source) == True
        assert self.operatingSystemAccessEvent.targetId == 55
        assert self.operatingSystemAccessEvent.targetClassUuid == source.uuid
        assert self.operatingSystemAccessEvent.targetComponentName == source.componentName
        assert self.operatingSystemAccessEvent.targetComponentType == source.componentType
        assert self.operatingSystemAccessEvent.targetSystemId == source.systemId
        assert self.operatingSystemAccessEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemAccessEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemAccessEvent.treat() == True
        assert self.operatingSystemAccessEvent.processed == True
        assert self.operatingSystemAccessEvent.untreat() == True
        assert self.operatingSystemAccessEvent.processed == False

        assert self.operatingSystemAccessEvent.lock() == True
        assert self.operatingSystemAccessEvent.set_target_from_instance(source) == False
        assert self.operatingSystemAccessEvent.update({"targetId": 1}) == False
        assert self.operatingSystemAccessEvent.unlock() == True
        assert self.operatingSystemAccessEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemAccessEvent
        except OperatingSystemAccessEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemAccessEvent
        with self.assertRaises(SystemComponentAccessEvent):
            raise self.operatingSystemAccessEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemAccessEvent
        with self.assertRaises(ClassAccessEvent):
            raise self.operatingSystemAccessEvent
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemAccessEvent
        with self.assertRaises(Event):
            raise self.operatingSystemAccessEvent
        with self.assertRaises(Exception):
            raise self.operatingSystemAccessEvent

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemAccessEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemAccessEvent.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemAccessEvent.__init_from_json__(received.to_json())

        assert received == self.operatingSystemAccessEvent
        assert received.checksum == self.operatingSystemAccessEvent.checksum
        assert received.accessorName == "test user"
        assert received.accessType == "read"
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

        target = OperatingSystemAccessEvent(readOnly=False)
        assert target.from_bytes(self.operatingSystemAccessEvent.to_bytes()) == True
        assert target == self.operatingSystemAccessEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemAccessEvent.to_dict()

        for key, alteredValue in [
            ("accessorName", "new user"),
            ("accessType", "write"),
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
            alteredOperatingSystemAccessEvent = OperatingSystemAccessEvent(readOnly=False)
            assert alteredOperatingSystemAccessEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemAccessEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemAccessEvent.clone(readOnly=False)
        assert clone != self.operatingSystemAccessEvent

        clone._uuid = self.operatingSystemAccessEvent.uuid
        clone._instantiationDatetime = self.operatingSystemAccessEvent.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemAccessEvent.lastModificationDatetime
        assert clone == self.operatingSystemAccessEvent
        assert self.operatingSystemAccessEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemAccessEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemAccessEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemAccessEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemAccessEvent.to_dict()) == True
        assert target.checksum == self.operatingSystemAccessEvent.checksum
