"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.operatingSystemAccessError import *

class Test_operatingSystemAccessError_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemAccessError

            attribute:
                operatingSystemAccessError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemAccessError(self, readOnly: bool = False):
        return OperatingSystemAccessError(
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
            eventType="operatingSystemAccessError",
            event="operating system access error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemAccessError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemAccessError",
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
            self.operatingSystemAccessError = self.build_operatingSystemAccessError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemAccessError.set_target_from_instance(source) == True
        assert self.operatingSystemAccessError.targetId == 55
        assert self.operatingSystemAccessError.targetClassUuid == source.uuid
        assert self.operatingSystemAccessError.targetComponentName == source.componentName
        assert self.operatingSystemAccessError.targetComponentType == source.componentType
        assert self.operatingSystemAccessError.targetSystemId == source.systemId
        assert self.operatingSystemAccessError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemAccessError.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemAccessError.treat() == True
        assert self.operatingSystemAccessError.processed == True
        assert self.operatingSystemAccessError.untreat() == True
        assert self.operatingSystemAccessError.processed == False

        assert self.operatingSystemAccessError.lock() == True
        assert self.operatingSystemAccessError.set_target_from_instance(source) == False
        assert self.operatingSystemAccessError.update({"targetId": 1}) == False
        assert self.operatingSystemAccessError.unlock() == True
        assert self.operatingSystemAccessError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemAccessError
        except OperatingSystemAccessError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemError):
            raise self.operatingSystemAccessError
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemAccessError
        with self.assertRaises(SystemComponentAccessError):
            raise self.operatingSystemAccessError
        with self.assertRaises(SystemComponentError):
            raise self.operatingSystemAccessError
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemAccessError
        with self.assertRaises(ClassAccessError):
            raise self.operatingSystemAccessError
        with self.assertRaises(ClassAccessEvent):
            raise self.operatingSystemAccessError
        with self.assertRaises(ClassError):
            raise self.operatingSystemAccessError
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemAccessError
        with self.assertRaises(Error):
            raise self.operatingSystemAccessError
        with self.assertRaises(Event):
            raise self.operatingSystemAccessError
        with self.assertRaises(Exception):
            raise self.operatingSystemAccessError

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemAccessError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemAccessError.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemAccessError.__init_from_json__(received.to_json())

        assert received == self.operatingSystemAccessError
        assert received.checksum == self.operatingSystemAccessError.checksum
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

        target = OperatingSystemAccessError(readOnly=False)
        assert target.from_bytes(self.operatingSystemAccessError.to_bytes()) == True
        assert target == self.operatingSystemAccessError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemAccessError.to_dict()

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
            alteredOperatingSystemAccessError = OperatingSystemAccessError(readOnly=False)
            assert alteredOperatingSystemAccessError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemAccessError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemAccessError.clone(readOnly=False)
        assert clone != self.operatingSystemAccessError

        clone._uuid = self.operatingSystemAccessError.uuid
        clone._instantiationDatetime = self.operatingSystemAccessError.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemAccessError.lastModificationDatetime
        assert clone == self.operatingSystemAccessError
        assert self.operatingSystemAccessError.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemAccessError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemAccessError(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemAccessError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemAccessError.to_dict()) == True
        assert target.checksum == self.operatingSystemAccessError.checksum
