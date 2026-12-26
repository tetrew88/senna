"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.failedUnregisterOperatingSystem import *

class Test_failedUnregisterOperatingSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedUnregisterOperatingSystem

            attribute:
                failedUnregisterOperatingSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUnregisterOperatingSystem(self, readOnly: bool = False):
        return FailedUnregisterOperatingSystem(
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
            eventType="failedUnregisterOperatingSystem",
            event="failed unregister operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnregisterOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnregisterOperatingSystem",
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
            self.failedUnregisterOperatingSystem = self.build_failedUnregisterOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUnregisterOperatingSystem.set_target_from_instance(source) == True
        assert self.failedUnregisterOperatingSystem.targetId == 55
        assert self.failedUnregisterOperatingSystem.targetClassUuid == source.uuid
        assert self.failedUnregisterOperatingSystem.targetComponentName == source.componentName
        assert self.failedUnregisterOperatingSystem.targetComponentType == source.componentType
        assert self.failedUnregisterOperatingSystem.targetSystemId == source.systemId
        assert self.failedUnregisterOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUnregisterOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedUnregisterOperatingSystem.treat() == True
        assert self.failedUnregisterOperatingSystem.processed == True
        assert self.failedUnregisterOperatingSystem.untreat() == True
        assert self.failedUnregisterOperatingSystem.processed == False

        assert self.failedUnregisterOperatingSystem.lock() == True
        assert self.failedUnregisterOperatingSystem.set_target_from_instance(source) == False
        assert self.failedUnregisterOperatingSystem.update({"targetId": 1}) == False
        assert self.failedUnregisterOperatingSystem.unlock() == True
        assert self.failedUnregisterOperatingSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUnregisterOperatingSystem
        except FailedUnregisterOperatingSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStorageError):
            raise self.failedUnregisterOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise self.failedUnregisterOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedUnregisterOperatingSystem
        with self.assertRaises(FailedUnregisterSystemComponent):
            raise self.failedUnregisterOperatingSystem
        with self.assertRaises(SystemComponentStorageError):
            raise self.failedUnregisterOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise self.failedUnregisterOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUnregisterOperatingSystem
        with self.assertRaises(ClassStorageError):
            raise self.failedUnregisterOperatingSystem
        with self.assertRaises(ClassStorageEvent):
            raise self.failedUnregisterOperatingSystem
        with self.assertRaises(ClassError):
            raise self.failedUnregisterOperatingSystem
        with self.assertRaises(ClassEvent):
            raise self.failedUnregisterOperatingSystem
        with self.assertRaises(Error):
            raise self.failedUnregisterOperatingSystem
        with self.assertRaises(Event):
            raise self.failedUnregisterOperatingSystem
        with self.assertRaises(Exception):
            raise self.failedUnregisterOperatingSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedUnregisterOperatingSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUnregisterOperatingSystem.__init_from_bytes__(received.to_bytes())
                received = FailedUnregisterOperatingSystem.__init_from_json__(received.to_json())

        assert received == self.failedUnregisterOperatingSystem
        assert received.checksum == self.failedUnregisterOperatingSystem.checksum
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

        target = FailedUnregisterOperatingSystem(readOnly=False)
        assert target.from_bytes(self.failedUnregisterOperatingSystem.to_bytes()) == True
        assert target == self.failedUnregisterOperatingSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUnregisterOperatingSystem.to_dict()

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
            alteredFailedUnregisterOperatingSystem = FailedUnregisterOperatingSystem(readOnly=False)
            assert alteredFailedUnregisterOperatingSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUnregisterOperatingSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUnregisterOperatingSystem.clone(readOnly=False)
        assert clone != self.failedUnregisterOperatingSystem

        clone._uuid = self.failedUnregisterOperatingSystem.uuid
        clone._instantiationDatetime = self.failedUnregisterOperatingSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedUnregisterOperatingSystem.lastModificationDatetime
        assert clone == self.failedUnregisterOperatingSystem
        assert self.failedUnregisterOperatingSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUnregisterOperatingSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUnregisterOperatingSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUnregisterOperatingSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUnregisterOperatingSystem.to_dict()) == True
        assert target.checksum == self.failedUnregisterOperatingSystem.checksum
