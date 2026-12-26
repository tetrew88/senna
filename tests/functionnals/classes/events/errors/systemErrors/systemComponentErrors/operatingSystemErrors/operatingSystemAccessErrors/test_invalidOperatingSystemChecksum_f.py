"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.invalidOperatingSystemChecksum import *

class Test_invalidOperatingSystemChecksum_f(unittest.TestCase):
    """
        functional testing class of the InvalidOperatingSystemChecksum

            attribute:
                invalidOperatingSystemChecksum: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_invalidOperatingSystemChecksum(self, readOnly: bool = False):
        return InvalidOperatingSystemChecksum(
            id=1,
            expectedChecksum="aaaaaaaa",
            actualChecksum="bbbbbbbb",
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
            eventType="invalidOperatingSystemChecksum",
            event="invalid operating system checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="InvalidOperatingSystemChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="InvalidOperatingSystemChecksum",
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
            self.invalidOperatingSystemChecksum = self.build_invalidOperatingSystemChecksum()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.invalidOperatingSystemChecksum.set_target_from_instance(source) == True
        assert self.invalidOperatingSystemChecksum.targetId == 55
        assert self.invalidOperatingSystemChecksum.targetClassUuid == source.uuid
        assert self.invalidOperatingSystemChecksum.targetComponentName == source.componentName
        assert self.invalidOperatingSystemChecksum.targetComponentType == source.componentType
        assert self.invalidOperatingSystemChecksum.targetSystemId == source.systemId
        assert self.invalidOperatingSystemChecksum.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.invalidOperatingSystemChecksum.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.invalidOperatingSystemChecksum.treat() == True
        assert self.invalidOperatingSystemChecksum.processed == True
        assert self.invalidOperatingSystemChecksum.untreat() == True
        assert self.invalidOperatingSystemChecksum.processed == False

        assert self.invalidOperatingSystemChecksum.lock() == True
        assert self.invalidOperatingSystemChecksum.set_target_from_instance(source) == False
        assert self.invalidOperatingSystemChecksum.update({"targetId": 1}) == False
        assert self.invalidOperatingSystemChecksum.unlock() == True
        assert self.invalidOperatingSystemChecksum.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.invalidOperatingSystemChecksum
        except InvalidOperatingSystemChecksum as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemAccessError):
            raise self.invalidOperatingSystemChecksum
        with self.assertRaises(OperatingSystemError):
            raise self.invalidOperatingSystemChecksum
        with self.assertRaises(OperatingSystemEvent):
            raise self.invalidOperatingSystemChecksum
        with self.assertRaises(InvalidSystemComponentChecksum):
            raise self.invalidOperatingSystemChecksum
        with self.assertRaises(SystemComponentAccessError):
            raise self.invalidOperatingSystemChecksum
        with self.assertRaises(SystemComponentError):
            raise self.invalidOperatingSystemChecksum
        with self.assertRaises(SystemComponentEvent):
            raise self.invalidOperatingSystemChecksum
        with self.assertRaises(ClassAccessError):
            raise self.invalidOperatingSystemChecksum
        with self.assertRaises(ClassAccessEvent):
            raise self.invalidOperatingSystemChecksum
        with self.assertRaises(ClassError):
            raise self.invalidOperatingSystemChecksum
        with self.assertRaises(ClassEvent):
            raise self.invalidOperatingSystemChecksum
        with self.assertRaises(Error):
            raise self.invalidOperatingSystemChecksum
        with self.assertRaises(Event):
            raise self.invalidOperatingSystemChecksum
        with self.assertRaises(Exception):
            raise self.invalidOperatingSystemChecksum

    def test_scenario_serialization_pipeline(self):
        received = self.invalidOperatingSystemChecksum

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = InvalidOperatingSystemChecksum.__init_from_bytes__(received.to_bytes())
                received = InvalidOperatingSystemChecksum.__init_from_json__(received.to_json())

        assert received == self.invalidOperatingSystemChecksum
        assert received.checksum == self.invalidOperatingSystemChecksum.checksum
        assert received.expectedChecksum == "aaaaaaaa"
        assert received.actualChecksum == "bbbbbbbb"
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

        target = InvalidOperatingSystemChecksum(readOnly=False)
        assert target.from_bytes(self.invalidOperatingSystemChecksum.to_bytes()) == True
        assert target == self.invalidOperatingSystemChecksum

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.invalidOperatingSystemChecksum.to_dict()

        for key, alteredValue in [
            ("expectedChecksum", "cccccccc"),
            ("actualChecksum", "dddddddd"),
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
            alteredInvalidOperatingSystemChecksum = InvalidOperatingSystemChecksum(readOnly=False)
            assert alteredInvalidOperatingSystemChecksum.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredInvalidOperatingSystemChecksum.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.invalidOperatingSystemChecksum.clone(readOnly=False)
        assert clone != self.invalidOperatingSystemChecksum

        clone._uuid = self.invalidOperatingSystemChecksum.uuid
        clone._instantiationDatetime = self.invalidOperatingSystemChecksum.instantiationDatetime
        clone._lastModificationDatetime = self.invalidOperatingSystemChecksum.lastModificationDatetime
        assert clone == self.invalidOperatingSystemChecksum
        assert self.invalidOperatingSystemChecksum.diff(clone) == {}

        clone.targetId = 88
        assert self.invalidOperatingSystemChecksum.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = InvalidOperatingSystemChecksum(readOnly=False)
        checksum = target.checksum
        corrupted = self.invalidOperatingSystemChecksum.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.invalidOperatingSystemChecksum.to_dict()) == True
        assert target.checksum == self.invalidOperatingSystemChecksum.checksum
