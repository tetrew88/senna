"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.failedLoadOperatingSystem import *

class Test_failedLoadOperatingSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedLoadOperatingSystem

            attribute:
                failedLoadOperatingSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedLoadOperatingSystem(self, readOnly: bool = False):
        return FailedLoadOperatingSystem(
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
            eventType="failedLoadOperatingSystem",
            event="failed load operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedLoadOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedLoadOperatingSystem",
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
            self.failedLoadOperatingSystem = self.build_failedLoadOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedLoadOperatingSystem.set_target_from_instance(source) == True
        assert self.failedLoadOperatingSystem.targetId == 55
        assert self.failedLoadOperatingSystem.targetClassUuid == source.uuid
        assert self.failedLoadOperatingSystem.targetComponentName == source.componentName
        assert self.failedLoadOperatingSystem.targetComponentType == source.componentType
        assert self.failedLoadOperatingSystem.targetSystemId == source.systemId
        assert self.failedLoadOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedLoadOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedLoadOperatingSystem.treat() == True
        assert self.failedLoadOperatingSystem.processed == True
        assert self.failedLoadOperatingSystem.untreat() == True
        assert self.failedLoadOperatingSystem.processed == False

        assert self.failedLoadOperatingSystem.lock() == True
        assert self.failedLoadOperatingSystem.set_target_from_instance(source) == False
        assert self.failedLoadOperatingSystem.update({"targetId": 1}) == False
        assert self.failedLoadOperatingSystem.unlock() == True
        assert self.failedLoadOperatingSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedLoadOperatingSystem
        except FailedLoadOperatingSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStorageError):
            raise self.failedLoadOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise self.failedLoadOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedLoadOperatingSystem
        with self.assertRaises(FailedLoadSystemComponent):
            raise self.failedLoadOperatingSystem
        with self.assertRaises(SystemComponentStorageError):
            raise self.failedLoadOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise self.failedLoadOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise self.failedLoadOperatingSystem
        with self.assertRaises(ClassStorageError):
            raise self.failedLoadOperatingSystem
        with self.assertRaises(ClassStorageEvent):
            raise self.failedLoadOperatingSystem
        with self.assertRaises(ClassError):
            raise self.failedLoadOperatingSystem
        with self.assertRaises(ClassEvent):
            raise self.failedLoadOperatingSystem
        with self.assertRaises(Error):
            raise self.failedLoadOperatingSystem
        with self.assertRaises(Event):
            raise self.failedLoadOperatingSystem
        with self.assertRaises(Exception):
            raise self.failedLoadOperatingSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedLoadOperatingSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedLoadOperatingSystem.__init_from_bytes__(received.to_bytes())
                received = FailedLoadOperatingSystem.__init_from_json__(received.to_json())

        assert received == self.failedLoadOperatingSystem
        assert received.checksum == self.failedLoadOperatingSystem.checksum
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

        target = FailedLoadOperatingSystem(readOnly=False)
        assert target.from_bytes(self.failedLoadOperatingSystem.to_bytes()) == True
        assert target == self.failedLoadOperatingSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedLoadOperatingSystem.to_dict()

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
            alteredFailedLoadOperatingSystem = FailedLoadOperatingSystem(readOnly=False)
            assert alteredFailedLoadOperatingSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedLoadOperatingSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedLoadOperatingSystem.clone(readOnly=False)
        assert clone != self.failedLoadOperatingSystem

        clone._uuid = self.failedLoadOperatingSystem.uuid
        clone._instantiationDatetime = self.failedLoadOperatingSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedLoadOperatingSystem.lastModificationDatetime
        assert clone == self.failedLoadOperatingSystem
        assert self.failedLoadOperatingSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedLoadOperatingSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedLoadOperatingSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedLoadOperatingSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedLoadOperatingSystem.to_dict()) == True
        assert target.checksum == self.failedLoadOperatingSystem.checksum
