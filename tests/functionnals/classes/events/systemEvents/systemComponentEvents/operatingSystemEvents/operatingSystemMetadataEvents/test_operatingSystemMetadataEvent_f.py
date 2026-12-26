"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemMetadataEvent import *

class Test_operatingSystemMetadataEvent_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemMetadataEvent

            attribute:
                operatingSystemMetadataEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemMetadataEvent(self, readOnly: bool = False):
        return OperatingSystemMetadataEvent(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            eventType="operatingSystemMetadataEvent",
            event="operating system metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemMetadataEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemMetadataEvent",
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
            self.operatingSystemMetadataEvent = self.build_operatingSystemMetadataEvent()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemMetadataEvent.set_target_from_instance(source) == True
        assert self.operatingSystemMetadataEvent.targetId == 55
        assert self.operatingSystemMetadataEvent.targetClassUuid == source.uuid
        assert self.operatingSystemMetadataEvent.targetComponentName == source.componentName
        assert self.operatingSystemMetadataEvent.targetComponentType == source.componentType
        assert self.operatingSystemMetadataEvent.targetSystemId == source.systemId
        assert self.operatingSystemMetadataEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemMetadataEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemMetadataEvent.treat() == True
        assert self.operatingSystemMetadataEvent.processed == True
        assert self.operatingSystemMetadataEvent.untreat() == True
        assert self.operatingSystemMetadataEvent.processed == False

        assert self.operatingSystemMetadataEvent.lock() == True
        assert self.operatingSystemMetadataEvent.set_target_from_instance(source) == False
        assert self.operatingSystemMetadataEvent.update({"targetId": 1}) == False
        assert self.operatingSystemMetadataEvent.unlock() == True
        assert self.operatingSystemMetadataEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemMetadataEvent
        except OperatingSystemMetadataEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemMetadataEvent
        with self.assertRaises(SystemComponentMetadataEvent):
            raise self.operatingSystemMetadataEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemMetadataEvent
        with self.assertRaises(ClassMetadataEvent):
            raise self.operatingSystemMetadataEvent
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemMetadataEvent
        with self.assertRaises(Event):
            raise self.operatingSystemMetadataEvent
        with self.assertRaises(Exception):
            raise self.operatingSystemMetadataEvent

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemMetadataEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemMetadataEvent.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemMetadataEvent.__init_from_json__(received.to_json())

        assert received == self.operatingSystemMetadataEvent
        assert received.checksum == self.operatingSystemMetadataEvent.checksum
        assert received.metadataField == "description"
        assert received.modifiedKeys == ["description"]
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

        target = OperatingSystemMetadataEvent(readOnly=False)
        assert target.from_bytes(self.operatingSystemMetadataEvent.to_bytes()) == True
        assert target == self.operatingSystemMetadataEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemMetadataEvent.to_dict()

        for key, alteredValue in [
            ("metadataField", "tags"),
            ("modifiedKeys", ["tags"]),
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
            alteredOperatingSystemMetadataEvent = OperatingSystemMetadataEvent(readOnly=False)
            assert alteredOperatingSystemMetadataEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemMetadataEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemMetadataEvent.clone(readOnly=False)
        assert clone != self.operatingSystemMetadataEvent

        clone._uuid = self.operatingSystemMetadataEvent.uuid
        clone._instantiationDatetime = self.operatingSystemMetadataEvent.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemMetadataEvent.lastModificationDatetime
        assert clone == self.operatingSystemMetadataEvent
        assert self.operatingSystemMetadataEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemMetadataEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemMetadataEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemMetadataEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemMetadataEvent.to_dict()) == True
        assert target.checksum == self.operatingSystemMetadataEvent.checksum
