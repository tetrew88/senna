"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.failedRegisterOperatingSystem import *

class Test_failedRegisterOperatingSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedRegisterOperatingSystem

            attribute:
                failedRegisterOperatingSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedRegisterOperatingSystem(self, readOnly: bool = False):
        return FailedRegisterOperatingSystem(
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
            eventType="failedRegisterOperatingSystem",
            event="failed register operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRegisterOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRegisterOperatingSystem",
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
            self.failedRegisterOperatingSystem = self.build_failedRegisterOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedRegisterOperatingSystem.set_target_from_instance(source) == True
        assert self.failedRegisterOperatingSystem.targetId == 55
        assert self.failedRegisterOperatingSystem.targetClassUuid == source.uuid
        assert self.failedRegisterOperatingSystem.targetComponentName == source.componentName
        assert self.failedRegisterOperatingSystem.targetComponentType == source.componentType
        assert self.failedRegisterOperatingSystem.targetSystemId == source.systemId
        assert self.failedRegisterOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedRegisterOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedRegisterOperatingSystem.treat() == True
        assert self.failedRegisterOperatingSystem.processed == True
        assert self.failedRegisterOperatingSystem.untreat() == True
        assert self.failedRegisterOperatingSystem.processed == False

        assert self.failedRegisterOperatingSystem.lock() == True
        assert self.failedRegisterOperatingSystem.set_target_from_instance(source) == False
        assert self.failedRegisterOperatingSystem.update({"targetId": 1}) == False
        assert self.failedRegisterOperatingSystem.unlock() == True
        assert self.failedRegisterOperatingSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedRegisterOperatingSystem
        except FailedRegisterOperatingSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStorageError):
            raise self.failedRegisterOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise self.failedRegisterOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedRegisterOperatingSystem
        with self.assertRaises(FailedRegisterSystemComponent):
            raise self.failedRegisterOperatingSystem
        with self.assertRaises(SystemComponentStorageError):
            raise self.failedRegisterOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise self.failedRegisterOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise self.failedRegisterOperatingSystem
        with self.assertRaises(ClassStorageError):
            raise self.failedRegisterOperatingSystem
        with self.assertRaises(ClassStorageEvent):
            raise self.failedRegisterOperatingSystem
        with self.assertRaises(ClassError):
            raise self.failedRegisterOperatingSystem
        with self.assertRaises(ClassEvent):
            raise self.failedRegisterOperatingSystem
        with self.assertRaises(Error):
            raise self.failedRegisterOperatingSystem
        with self.assertRaises(Event):
            raise self.failedRegisterOperatingSystem
        with self.assertRaises(Exception):
            raise self.failedRegisterOperatingSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedRegisterOperatingSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedRegisterOperatingSystem.__init_from_bytes__(received.to_bytes())
                received = FailedRegisterOperatingSystem.__init_from_json__(received.to_json())

        assert received == self.failedRegisterOperatingSystem
        assert received.checksum == self.failedRegisterOperatingSystem.checksum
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

        target = FailedRegisterOperatingSystem(readOnly=False)
        assert target.from_bytes(self.failedRegisterOperatingSystem.to_bytes()) == True
        assert target == self.failedRegisterOperatingSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedRegisterOperatingSystem.to_dict()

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
            alteredFailedRegisterOperatingSystem = FailedRegisterOperatingSystem(readOnly=False)
            assert alteredFailedRegisterOperatingSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedRegisterOperatingSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedRegisterOperatingSystem.clone(readOnly=False)
        assert clone != self.failedRegisterOperatingSystem

        clone._uuid = self.failedRegisterOperatingSystem.uuid
        clone._instantiationDatetime = self.failedRegisterOperatingSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedRegisterOperatingSystem.lastModificationDatetime
        assert clone == self.failedRegisterOperatingSystem
        assert self.failedRegisterOperatingSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedRegisterOperatingSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedRegisterOperatingSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedRegisterOperatingSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedRegisterOperatingSystem.to_dict()) == True
        assert target.checksum == self.failedRegisterOperatingSystem.checksum
