"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemComparisonErrors.incompatibleOperatingSystemComparison import *

class Test_incompatibleOperatingSystemComparison_f(unittest.TestCase):
    """
        functional testing class of the IncompatibleOperatingSystemComparison

            attribute:
                incompatibleOperatingSystemComparison: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_incompatibleOperatingSystemComparison(self, readOnly: bool = False):
        return IncompatibleOperatingSystemComparison(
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
            eventType="incompatibleOperatingSystemComparison",
            event="incompatible operating system comparison",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="IncompatibleOperatingSystemComparison",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="IncompatibleOperatingSystemComparison",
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
            self.incompatibleOperatingSystemComparison = self.build_incompatibleOperatingSystemComparison()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.incompatibleOperatingSystemComparison.set_target_from_instance(source) == True
        assert self.incompatibleOperatingSystemComparison.targetId == 55
        assert self.incompatibleOperatingSystemComparison.targetClassUuid == source.uuid
        assert self.incompatibleOperatingSystemComparison.targetComponentName == source.componentName
        assert self.incompatibleOperatingSystemComparison.targetComponentType == source.componentType
        assert self.incompatibleOperatingSystemComparison.targetSystemId == source.systemId
        assert self.incompatibleOperatingSystemComparison.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.incompatibleOperatingSystemComparison.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.incompatibleOperatingSystemComparison.treat() == True
        assert self.incompatibleOperatingSystemComparison.processed == True
        assert self.incompatibleOperatingSystemComparison.untreat() == True
        assert self.incompatibleOperatingSystemComparison.processed == False

        assert self.incompatibleOperatingSystemComparison.lock() == True
        assert self.incompatibleOperatingSystemComparison.set_target_from_instance(source) == False
        assert self.incompatibleOperatingSystemComparison.update({"targetId": 1}) == False
        assert self.incompatibleOperatingSystemComparison.unlock() == True
        assert self.incompatibleOperatingSystemComparison.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.incompatibleOperatingSystemComparison
        except IncompatibleOperatingSystemComparison as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemComparisonError):
            raise self.incompatibleOperatingSystemComparison
        with self.assertRaises(OperatingSystemError):
            raise self.incompatibleOperatingSystemComparison
        with self.assertRaises(OperatingSystemEvent):
            raise self.incompatibleOperatingSystemComparison
        with self.assertRaises(IncompatibleSystemComponentComparison):
            raise self.incompatibleOperatingSystemComparison
        with self.assertRaises(SystemComponentComparisonError):
            raise self.incompatibleOperatingSystemComparison
        with self.assertRaises(SystemComponentError):
            raise self.incompatibleOperatingSystemComparison
        with self.assertRaises(SystemComponentEvent):
            raise self.incompatibleOperatingSystemComparison
        with self.assertRaises(ClassComparisonError):
            raise self.incompatibleOperatingSystemComparison
        with self.assertRaises(ClassComparisonEvent):
            raise self.incompatibleOperatingSystemComparison
        with self.assertRaises(ClassError):
            raise self.incompatibleOperatingSystemComparison
        with self.assertRaises(ClassEvent):
            raise self.incompatibleOperatingSystemComparison
        with self.assertRaises(Error):
            raise self.incompatibleOperatingSystemComparison
        with self.assertRaises(Event):
            raise self.incompatibleOperatingSystemComparison
        with self.assertRaises(Exception):
            raise self.incompatibleOperatingSystemComparison

    def test_scenario_serialization_pipeline(self):
        received = self.incompatibleOperatingSystemComparison

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = IncompatibleOperatingSystemComparison.__init_from_bytes__(received.to_bytes())
                received = IncompatibleOperatingSystemComparison.__init_from_json__(received.to_json())

        assert received == self.incompatibleOperatingSystemComparison
        assert received.checksum == self.incompatibleOperatingSystemComparison.checksum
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

        target = IncompatibleOperatingSystemComparison(readOnly=False)
        assert target.from_bytes(self.incompatibleOperatingSystemComparison.to_bytes()) == True
        assert target == self.incompatibleOperatingSystemComparison

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.incompatibleOperatingSystemComparison.to_dict()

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
            alteredIncompatibleOperatingSystemComparison = IncompatibleOperatingSystemComparison(readOnly=False)
            assert alteredIncompatibleOperatingSystemComparison.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredIncompatibleOperatingSystemComparison.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.incompatibleOperatingSystemComparison.clone(readOnly=False)
        assert clone != self.incompatibleOperatingSystemComparison

        clone._uuid = self.incompatibleOperatingSystemComparison.uuid
        clone._instantiationDatetime = self.incompatibleOperatingSystemComparison.instantiationDatetime
        clone._lastModificationDatetime = self.incompatibleOperatingSystemComparison.lastModificationDatetime
        assert clone == self.incompatibleOperatingSystemComparison
        assert self.incompatibleOperatingSystemComparison.diff(clone) == {}

        clone.targetId = 88
        assert self.incompatibleOperatingSystemComparison.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = IncompatibleOperatingSystemComparison(readOnly=False)
        checksum = target.checksum
        corrupted = self.incompatibleOperatingSystemComparison.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.incompatibleOperatingSystemComparison.to_dict()) == True
        assert target.checksum == self.incompatibleOperatingSystemComparison.checksum
