"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemComparisonErrors.failedCheckOperatingSystemDiff import *

class Test_failedCheckOperatingSystemDiff_f(unittest.TestCase):
    """
        functional testing class of the FailedCheckOperatingSystemDiff

            attribute:
                failedCheckOperatingSystemDiff: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCheckOperatingSystemDiff(self, readOnly: bool = False):
        return FailedCheckOperatingSystemDiff(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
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
            eventType="failedCheckOperatingSystemDiff",
            event="failed check operating system diff",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckOperatingSystemDiff",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckOperatingSystemDiff",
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
            self.failedCheckOperatingSystemDiff = self.build_failedCheckOperatingSystemDiff()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCheckOperatingSystemDiff.set_target_from_instance(source) == True
        assert self.failedCheckOperatingSystemDiff.targetId == 55
        assert self.failedCheckOperatingSystemDiff.targetClassUuid == source.uuid
        assert self.failedCheckOperatingSystemDiff.targetComponentName == source.componentName
        assert self.failedCheckOperatingSystemDiff.targetComponentType == source.componentType
        assert self.failedCheckOperatingSystemDiff.targetSystemId == source.systemId
        assert self.failedCheckOperatingSystemDiff.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedCheckOperatingSystemDiff.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedCheckOperatingSystemDiff.treat() == True
        assert self.failedCheckOperatingSystemDiff.processed == True
        assert self.failedCheckOperatingSystemDiff.untreat() == True
        assert self.failedCheckOperatingSystemDiff.processed == False

        assert self.failedCheckOperatingSystemDiff.lock() == True
        assert self.failedCheckOperatingSystemDiff.set_target_from_instance(source) == False
        assert self.failedCheckOperatingSystemDiff.update({"targetId": 1}) == False
        assert self.failedCheckOperatingSystemDiff.unlock() == True
        assert self.failedCheckOperatingSystemDiff.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCheckOperatingSystemDiff
        except FailedCheckOperatingSystemDiff as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemComparisonError):
            raise self.failedCheckOperatingSystemDiff
        with self.assertRaises(OperatingSystemError):
            raise self.failedCheckOperatingSystemDiff
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedCheckOperatingSystemDiff
        with self.assertRaises(FailedCheckSystemComponentDiff):
            raise self.failedCheckOperatingSystemDiff
        with self.assertRaises(SystemComponentComparisonError):
            raise self.failedCheckOperatingSystemDiff
        with self.assertRaises(SystemComponentError):
            raise self.failedCheckOperatingSystemDiff
        with self.assertRaises(SystemComponentEvent):
            raise self.failedCheckOperatingSystemDiff
        with self.assertRaises(ClassComparisonError):
            raise self.failedCheckOperatingSystemDiff
        with self.assertRaises(ClassComparisonEvent):
            raise self.failedCheckOperatingSystemDiff
        with self.assertRaises(ClassError):
            raise self.failedCheckOperatingSystemDiff
        with self.assertRaises(ClassEvent):
            raise self.failedCheckOperatingSystemDiff
        with self.assertRaises(Error):
            raise self.failedCheckOperatingSystemDiff
        with self.assertRaises(Event):
            raise self.failedCheckOperatingSystemDiff
        with self.assertRaises(Exception):
            raise self.failedCheckOperatingSystemDiff

    def test_scenario_serialization_pipeline(self):
        received = self.failedCheckOperatingSystemDiff

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCheckOperatingSystemDiff.__init_from_bytes__(received.to_bytes())
                received = FailedCheckOperatingSystemDiff.__init_from_json__(received.to_json())

        assert received == self.failedCheckOperatingSystemDiff
        assert received.checksum == self.failedCheckOperatingSystemDiff.checksum
        assert received.comparedId == 50
        assert received.comparedClassUuid == "test-compared-uuid"
        assert received.comparedClassName == "TestCompared"
        assert received.comparedClassId == 14
        assert received.comparedClassCode == 320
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

        target = FailedCheckOperatingSystemDiff(readOnly=False)
        assert target.from_bytes(self.failedCheckOperatingSystemDiff.to_bytes()) == True
        assert target == self.failedCheckOperatingSystemDiff

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCheckOperatingSystemDiff.to_dict()

        for key, alteredValue in [
            ("comparedId", 51),
            ("comparedClassUuid", "new-compared-uuid"),
            ("comparedClassName", "NewCompared"),
            ("comparedClassId", 15),
            ("comparedClassCode", 321),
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
            alteredFailedCheckOperatingSystemDiff = FailedCheckOperatingSystemDiff(readOnly=False)
            assert alteredFailedCheckOperatingSystemDiff.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCheckOperatingSystemDiff.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCheckOperatingSystemDiff.clone(readOnly=False)
        assert clone != self.failedCheckOperatingSystemDiff

        clone._uuid = self.failedCheckOperatingSystemDiff.uuid
        clone._instantiationDatetime = self.failedCheckOperatingSystemDiff.instantiationDatetime
        clone._lastModificationDatetime = self.failedCheckOperatingSystemDiff.lastModificationDatetime
        assert clone == self.failedCheckOperatingSystemDiff
        assert self.failedCheckOperatingSystemDiff.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCheckOperatingSystemDiff.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCheckOperatingSystemDiff(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCheckOperatingSystemDiff.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCheckOperatingSystemDiff.to_dict()) == True
        assert target.checksum == self.failedCheckOperatingSystemDiff.checksum
