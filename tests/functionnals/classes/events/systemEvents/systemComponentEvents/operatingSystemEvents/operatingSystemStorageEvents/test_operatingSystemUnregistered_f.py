"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemUnregistered import *

class Test_operatingSystemUnregistered_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemUnregistered

            attribute:
                operatingSystemUnregistered: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemUnregistered(self, readOnly: bool = False):
        return OperatingSystemUnregistered(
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
            eventType="operatingSystemUnregistered",
            event="operating system unregistered",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemUnregistered",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemUnregistered",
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
            self.operatingSystemUnregistered = self.build_operatingSystemUnregistered()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemUnregistered.set_target_from_instance(source) == True
        assert self.operatingSystemUnregistered.targetId == 55
        assert self.operatingSystemUnregistered.targetClassUuid == source.uuid
        assert self.operatingSystemUnregistered.targetComponentName == source.componentName
        assert self.operatingSystemUnregistered.targetComponentType == source.componentType
        assert self.operatingSystemUnregistered.targetSystemId == source.systemId
        assert self.operatingSystemUnregistered.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemUnregistered.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemUnregistered.treat() == True
        assert self.operatingSystemUnregistered.processed == True
        assert self.operatingSystemUnregistered.untreat() == True
        assert self.operatingSystemUnregistered.processed == False

        assert self.operatingSystemUnregistered.lock() == True
        assert self.operatingSystemUnregistered.set_target_from_instance(source) == False
        assert self.operatingSystemUnregistered.update({"targetId": 1}) == False
        assert self.operatingSystemUnregistered.unlock() == True
        assert self.operatingSystemUnregistered.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemUnregistered
        except OperatingSystemUnregistered as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStorageEvent):
            raise self.operatingSystemUnregistered
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemUnregistered
        with self.assertRaises(SystemComponentUnregistered):
            raise self.operatingSystemUnregistered
        with self.assertRaises(SystemComponentStorageEvent):
            raise self.operatingSystemUnregistered
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemUnregistered
        with self.assertRaises(ClassStorageEvent):
            raise self.operatingSystemUnregistered
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemUnregistered
        with self.assertRaises(Event):
            raise self.operatingSystemUnregistered
        with self.assertRaises(Exception):
            raise self.operatingSystemUnregistered

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemUnregistered

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemUnregistered.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemUnregistered.__init_from_json__(received.to_json())

        assert received == self.operatingSystemUnregistered
        assert received.checksum == self.operatingSystemUnregistered.checksum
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

        target = OperatingSystemUnregistered(readOnly=False)
        assert target.from_bytes(self.operatingSystemUnregistered.to_bytes()) == True
        assert target == self.operatingSystemUnregistered

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemUnregistered.to_dict()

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
            alteredOperatingSystemUnregistered = OperatingSystemUnregistered(readOnly=False)
            assert alteredOperatingSystemUnregistered.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemUnregistered.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemUnregistered.clone(readOnly=False)
        assert clone != self.operatingSystemUnregistered

        clone._uuid = self.operatingSystemUnregistered.uuid
        clone._instantiationDatetime = self.operatingSystemUnregistered.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemUnregistered.lastModificationDatetime
        assert clone == self.operatingSystemUnregistered
        assert self.operatingSystemUnregistered.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemUnregistered.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemUnregistered(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemUnregistered.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemUnregistered.to_dict()) == True
        assert target.checksum == self.operatingSystemUnregistered.checksum
