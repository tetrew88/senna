"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemStorageEvent import *

class Test_operatingSystemStorageEvent_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemStorageEvent

            attribute:
                operatingSystemStorageEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemStorageEvent(self, readOnly: bool = False):
        return OperatingSystemStorageEvent(
            id=1,
            storageName="test storage",
            storageAction="saved",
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
            eventType="operatingSystemStorageEvent",
            event="operating system storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemStorageEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemStorageEvent",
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
            self.operatingSystemStorageEvent = self.build_operatingSystemStorageEvent()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemStorageEvent.set_target_from_instance(source) == True
        assert self.operatingSystemStorageEvent.targetId == 55
        assert self.operatingSystemStorageEvent.targetClassUuid == source.uuid
        assert self.operatingSystemStorageEvent.targetComponentName == source.componentName
        assert self.operatingSystemStorageEvent.targetComponentType == source.componentType
        assert self.operatingSystemStorageEvent.targetSystemId == source.systemId
        assert self.operatingSystemStorageEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemStorageEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemStorageEvent.treat() == True
        assert self.operatingSystemStorageEvent.processed == True
        assert self.operatingSystemStorageEvent.untreat() == True
        assert self.operatingSystemStorageEvent.processed == False

        assert self.operatingSystemStorageEvent.lock() == True
        assert self.operatingSystemStorageEvent.set_target_from_instance(source) == False
        assert self.operatingSystemStorageEvent.update({"targetId": 1}) == False
        assert self.operatingSystemStorageEvent.unlock() == True
        assert self.operatingSystemStorageEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemStorageEvent
        except OperatingSystemStorageEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemStorageEvent
        with self.assertRaises(SystemComponentStorageEvent):
            raise self.operatingSystemStorageEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemStorageEvent
        with self.assertRaises(ClassStorageEvent):
            raise self.operatingSystemStorageEvent
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemStorageEvent
        with self.assertRaises(Event):
            raise self.operatingSystemStorageEvent
        with self.assertRaises(Exception):
            raise self.operatingSystemStorageEvent

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemStorageEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemStorageEvent.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemStorageEvent.__init_from_json__(received.to_json())

        assert received == self.operatingSystemStorageEvent
        assert received.checksum == self.operatingSystemStorageEvent.checksum
        assert received.storageName == "test storage"
        assert received.storageAction == "saved"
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

        target = OperatingSystemStorageEvent(readOnly=False)
        assert target.from_bytes(self.operatingSystemStorageEvent.to_bytes()) == True
        assert target == self.operatingSystemStorageEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemStorageEvent.to_dict()

        for key, alteredValue in [
            ("storageName", "new storage"),
            ("storageAction", "loaded"),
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
            alteredOperatingSystemStorageEvent = OperatingSystemStorageEvent(readOnly=False)
            assert alteredOperatingSystemStorageEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemStorageEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemStorageEvent.clone(readOnly=False)
        assert clone != self.operatingSystemStorageEvent

        clone._uuid = self.operatingSystemStorageEvent.uuid
        clone._instantiationDatetime = self.operatingSystemStorageEvent.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemStorageEvent.lastModificationDatetime
        assert clone == self.operatingSystemStorageEvent
        assert self.operatingSystemStorageEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemStorageEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemStorageEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemStorageEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemStorageEvent.to_dict()) == True
        assert target.checksum == self.operatingSystemStorageEvent.checksum
