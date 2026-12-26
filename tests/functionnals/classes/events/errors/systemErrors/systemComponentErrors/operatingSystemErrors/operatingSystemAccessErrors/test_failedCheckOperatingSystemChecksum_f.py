"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.failedCheckOperatingSystemChecksum import *

class Test_failedCheckOperatingSystemChecksum_f(unittest.TestCase):
    """
        functional testing class of the FailedCheckOperatingSystemChecksum

            attribute:
                failedCheckOperatingSystemChecksum: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCheckOperatingSystemChecksum(self, readOnly: bool = False):
        return FailedCheckOperatingSystemChecksum(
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
            eventType="failedCheckOperatingSystemChecksum",
            event="failed check operating system checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckOperatingSystemChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckOperatingSystemChecksum",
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
            self.failedCheckOperatingSystemChecksum = self.build_failedCheckOperatingSystemChecksum()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCheckOperatingSystemChecksum.set_target_from_instance(source) == True
        assert self.failedCheckOperatingSystemChecksum.targetId == 55
        assert self.failedCheckOperatingSystemChecksum.targetClassUuid == source.uuid
        assert self.failedCheckOperatingSystemChecksum.targetComponentName == source.componentName
        assert self.failedCheckOperatingSystemChecksum.targetComponentType == source.componentType
        assert self.failedCheckOperatingSystemChecksum.targetSystemId == source.systemId
        assert self.failedCheckOperatingSystemChecksum.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedCheckOperatingSystemChecksum.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedCheckOperatingSystemChecksum.treat() == True
        assert self.failedCheckOperatingSystemChecksum.processed == True
        assert self.failedCheckOperatingSystemChecksum.untreat() == True
        assert self.failedCheckOperatingSystemChecksum.processed == False

        assert self.failedCheckOperatingSystemChecksum.lock() == True
        assert self.failedCheckOperatingSystemChecksum.set_target_from_instance(source) == False
        assert self.failedCheckOperatingSystemChecksum.update({"targetId": 1}) == False
        assert self.failedCheckOperatingSystemChecksum.unlock() == True
        assert self.failedCheckOperatingSystemChecksum.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCheckOperatingSystemChecksum
        except FailedCheckOperatingSystemChecksum as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemAccessError):
            raise self.failedCheckOperatingSystemChecksum
        with self.assertRaises(OperatingSystemError):
            raise self.failedCheckOperatingSystemChecksum
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedCheckOperatingSystemChecksum
        with self.assertRaises(FailedCheckSystemComponentChecksum):
            raise self.failedCheckOperatingSystemChecksum
        with self.assertRaises(SystemComponentAccessError):
            raise self.failedCheckOperatingSystemChecksum
        with self.assertRaises(SystemComponentError):
            raise self.failedCheckOperatingSystemChecksum
        with self.assertRaises(SystemComponentEvent):
            raise self.failedCheckOperatingSystemChecksum
        with self.assertRaises(ClassAccessError):
            raise self.failedCheckOperatingSystemChecksum
        with self.assertRaises(ClassAccessEvent):
            raise self.failedCheckOperatingSystemChecksum
        with self.assertRaises(ClassError):
            raise self.failedCheckOperatingSystemChecksum
        with self.assertRaises(ClassEvent):
            raise self.failedCheckOperatingSystemChecksum
        with self.assertRaises(Error):
            raise self.failedCheckOperatingSystemChecksum
        with self.assertRaises(Event):
            raise self.failedCheckOperatingSystemChecksum
        with self.assertRaises(Exception):
            raise self.failedCheckOperatingSystemChecksum

    def test_scenario_serialization_pipeline(self):
        received = self.failedCheckOperatingSystemChecksum

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCheckOperatingSystemChecksum.__init_from_bytes__(received.to_bytes())
                received = FailedCheckOperatingSystemChecksum.__init_from_json__(received.to_json())

        assert received == self.failedCheckOperatingSystemChecksum
        assert received.checksum == self.failedCheckOperatingSystemChecksum.checksum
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

        target = FailedCheckOperatingSystemChecksum(readOnly=False)
        assert target.from_bytes(self.failedCheckOperatingSystemChecksum.to_bytes()) == True
        assert target == self.failedCheckOperatingSystemChecksum

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCheckOperatingSystemChecksum.to_dict()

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
            alteredFailedCheckOperatingSystemChecksum = FailedCheckOperatingSystemChecksum(readOnly=False)
            assert alteredFailedCheckOperatingSystemChecksum.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCheckOperatingSystemChecksum.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCheckOperatingSystemChecksum.clone(readOnly=False)
        assert clone != self.failedCheckOperatingSystemChecksum

        clone._uuid = self.failedCheckOperatingSystemChecksum.uuid
        clone._instantiationDatetime = self.failedCheckOperatingSystemChecksum.instantiationDatetime
        clone._lastModificationDatetime = self.failedCheckOperatingSystemChecksum.lastModificationDatetime
        assert clone == self.failedCheckOperatingSystemChecksum
        assert self.failedCheckOperatingSystemChecksum.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCheckOperatingSystemChecksum.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCheckOperatingSystemChecksum(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCheckOperatingSystemChecksum.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCheckOperatingSystemChecksum.to_dict()) == True
        assert target.checksum == self.failedCheckOperatingSystemChecksum.checksum
