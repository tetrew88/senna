"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.failedSaveOperatingSystem import *

class Test_failedSaveOperatingSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedSaveOperatingSystem

            attribute:
                failedSaveOperatingSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedSaveOperatingSystem(self, readOnly: bool = False):
        return FailedSaveOperatingSystem(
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
            eventType="failedSaveOperatingSystem",
            event="failed save operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSaveOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSaveOperatingSystem",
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
            self.failedSaveOperatingSystem = self.build_failedSaveOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedSaveOperatingSystem.set_target_from_instance(source) == True
        assert self.failedSaveOperatingSystem.targetId == 55
        assert self.failedSaveOperatingSystem.targetClassUuid == source.uuid
        assert self.failedSaveOperatingSystem.targetComponentName == source.componentName
        assert self.failedSaveOperatingSystem.targetComponentType == source.componentType
        assert self.failedSaveOperatingSystem.targetSystemId == source.systemId
        assert self.failedSaveOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedSaveOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedSaveOperatingSystem.treat() == True
        assert self.failedSaveOperatingSystem.processed == True
        assert self.failedSaveOperatingSystem.untreat() == True
        assert self.failedSaveOperatingSystem.processed == False

        assert self.failedSaveOperatingSystem.lock() == True
        assert self.failedSaveOperatingSystem.set_target_from_instance(source) == False
        assert self.failedSaveOperatingSystem.update({"targetId": 1}) == False
        assert self.failedSaveOperatingSystem.unlock() == True
        assert self.failedSaveOperatingSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedSaveOperatingSystem
        except FailedSaveOperatingSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStorageError):
            raise self.failedSaveOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise self.failedSaveOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedSaveOperatingSystem
        with self.assertRaises(FailedSaveSystemComponent):
            raise self.failedSaveOperatingSystem
        with self.assertRaises(SystemComponentStorageError):
            raise self.failedSaveOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise self.failedSaveOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise self.failedSaveOperatingSystem
        with self.assertRaises(ClassStorageError):
            raise self.failedSaveOperatingSystem
        with self.assertRaises(ClassStorageEvent):
            raise self.failedSaveOperatingSystem
        with self.assertRaises(ClassError):
            raise self.failedSaveOperatingSystem
        with self.assertRaises(ClassEvent):
            raise self.failedSaveOperatingSystem
        with self.assertRaises(Error):
            raise self.failedSaveOperatingSystem
        with self.assertRaises(Event):
            raise self.failedSaveOperatingSystem
        with self.assertRaises(Exception):
            raise self.failedSaveOperatingSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedSaveOperatingSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedSaveOperatingSystem.__init_from_bytes__(received.to_bytes())
                received = FailedSaveOperatingSystem.__init_from_json__(received.to_json())

        assert received == self.failedSaveOperatingSystem
        assert received.checksum == self.failedSaveOperatingSystem.checksum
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

        target = FailedSaveOperatingSystem(readOnly=False)
        assert target.from_bytes(self.failedSaveOperatingSystem.to_bytes()) == True
        assert target == self.failedSaveOperatingSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedSaveOperatingSystem.to_dict()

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
            alteredFailedSaveOperatingSystem = FailedSaveOperatingSystem(readOnly=False)
            assert alteredFailedSaveOperatingSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedSaveOperatingSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedSaveOperatingSystem.clone(readOnly=False)
        assert clone != self.failedSaveOperatingSystem

        clone._uuid = self.failedSaveOperatingSystem.uuid
        clone._instantiationDatetime = self.failedSaveOperatingSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedSaveOperatingSystem.lastModificationDatetime
        assert clone == self.failedSaveOperatingSystem
        assert self.failedSaveOperatingSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedSaveOperatingSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedSaveOperatingSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedSaveOperatingSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedSaveOperatingSystem.to_dict()) == True
        assert target.checksum == self.failedSaveOperatingSystem.checksum
