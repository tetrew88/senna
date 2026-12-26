"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.operatingSystemStorageError import *

class Test_operatingSystemStorageError_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemStorageError

            attribute:
                operatingSystemStorageError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemStorageError(self, readOnly: bool = False):
        return OperatingSystemStorageError(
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
            eventType="operatingSystemStorageError",
            event="operating system storage error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemStorageError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemStorageError",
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
            self.operatingSystemStorageError = self.build_operatingSystemStorageError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemStorageError.set_target_from_instance(source) == True
        assert self.operatingSystemStorageError.targetId == 55
        assert self.operatingSystemStorageError.targetClassUuid == source.uuid
        assert self.operatingSystemStorageError.targetComponentName == source.componentName
        assert self.operatingSystemStorageError.targetComponentType == source.componentType
        assert self.operatingSystemStorageError.targetSystemId == source.systemId
        assert self.operatingSystemStorageError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemStorageError.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemStorageError.treat() == True
        assert self.operatingSystemStorageError.processed == True
        assert self.operatingSystemStorageError.untreat() == True
        assert self.operatingSystemStorageError.processed == False

        assert self.operatingSystemStorageError.lock() == True
        assert self.operatingSystemStorageError.set_target_from_instance(source) == False
        assert self.operatingSystemStorageError.update({"targetId": 1}) == False
        assert self.operatingSystemStorageError.unlock() == True
        assert self.operatingSystemStorageError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemStorageError
        except OperatingSystemStorageError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemError):
            raise self.operatingSystemStorageError
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemStorageError
        with self.assertRaises(SystemComponentStorageError):
            raise self.operatingSystemStorageError
        with self.assertRaises(SystemComponentError):
            raise self.operatingSystemStorageError
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemStorageError
        with self.assertRaises(ClassStorageError):
            raise self.operatingSystemStorageError
        with self.assertRaises(ClassStorageEvent):
            raise self.operatingSystemStorageError
        with self.assertRaises(ClassError):
            raise self.operatingSystemStorageError
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemStorageError
        with self.assertRaises(Error):
            raise self.operatingSystemStorageError
        with self.assertRaises(Event):
            raise self.operatingSystemStorageError
        with self.assertRaises(Exception):
            raise self.operatingSystemStorageError

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemStorageError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemStorageError.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemStorageError.__init_from_json__(received.to_json())

        assert received == self.operatingSystemStorageError
        assert received.checksum == self.operatingSystemStorageError.checksum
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

        target = OperatingSystemStorageError(readOnly=False)
        assert target.from_bytes(self.operatingSystemStorageError.to_bytes()) == True
        assert target == self.operatingSystemStorageError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemStorageError.to_dict()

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
            alteredOperatingSystemStorageError = OperatingSystemStorageError(readOnly=False)
            assert alteredOperatingSystemStorageError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemStorageError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemStorageError.clone(readOnly=False)
        assert clone != self.operatingSystemStorageError

        clone._uuid = self.operatingSystemStorageError.uuid
        clone._instantiationDatetime = self.operatingSystemStorageError.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemStorageError.lastModificationDatetime
        assert clone == self.operatingSystemStorageError
        assert self.operatingSystemStorageError.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemStorageError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemStorageError(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemStorageError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemStorageError.to_dict()) == True
        assert target.checksum == self.operatingSystemStorageError.checksum
