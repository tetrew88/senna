"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemComparisonErrors.operatingSystemComparisonError import *

class Test_operatingSystemComparisonError_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemComparisonError

            attribute:
                operatingSystemComparisonError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemComparisonError(self, readOnly: bool = False):
        return OperatingSystemComparisonError(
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
            eventType="operatingSystemComparisonError",
            event="operating system comparison error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemComparisonError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemComparisonError",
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
            self.operatingSystemComparisonError = self.build_operatingSystemComparisonError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemComparisonError.set_target_from_instance(source) == True
        assert self.operatingSystemComparisonError.targetId == 55
        assert self.operatingSystemComparisonError.targetClassUuid == source.uuid
        assert self.operatingSystemComparisonError.targetComponentName == source.componentName
        assert self.operatingSystemComparisonError.targetComponentType == source.componentType
        assert self.operatingSystemComparisonError.targetSystemId == source.systemId
        assert self.operatingSystemComparisonError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemComparisonError.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemComparisonError.treat() == True
        assert self.operatingSystemComparisonError.processed == True
        assert self.operatingSystemComparisonError.untreat() == True
        assert self.operatingSystemComparisonError.processed == False

        assert self.operatingSystemComparisonError.lock() == True
        assert self.operatingSystemComparisonError.set_target_from_instance(source) == False
        assert self.operatingSystemComparisonError.update({"targetId": 1}) == False
        assert self.operatingSystemComparisonError.unlock() == True
        assert self.operatingSystemComparisonError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemComparisonError
        except OperatingSystemComparisonError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemError):
            raise self.operatingSystemComparisonError
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemComparisonError
        with self.assertRaises(SystemComponentComparisonError):
            raise self.operatingSystemComparisonError
        with self.assertRaises(SystemComponentError):
            raise self.operatingSystemComparisonError
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemComparisonError
        with self.assertRaises(ClassComparisonError):
            raise self.operatingSystemComparisonError
        with self.assertRaises(ClassComparisonEvent):
            raise self.operatingSystemComparisonError
        with self.assertRaises(ClassError):
            raise self.operatingSystemComparisonError
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemComparisonError
        with self.assertRaises(Error):
            raise self.operatingSystemComparisonError
        with self.assertRaises(Event):
            raise self.operatingSystemComparisonError
        with self.assertRaises(Exception):
            raise self.operatingSystemComparisonError

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemComparisonError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemComparisonError.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemComparisonError.__init_from_json__(received.to_json())

        assert received == self.operatingSystemComparisonError
        assert received.checksum == self.operatingSystemComparisonError.checksum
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

        target = OperatingSystemComparisonError(readOnly=False)
        assert target.from_bytes(self.operatingSystemComparisonError.to_bytes()) == True
        assert target == self.operatingSystemComparisonError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemComparisonError.to_dict()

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
            alteredOperatingSystemComparisonError = OperatingSystemComparisonError(readOnly=False)
            assert alteredOperatingSystemComparisonError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemComparisonError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemComparisonError.clone(readOnly=False)
        assert clone != self.operatingSystemComparisonError

        clone._uuid = self.operatingSystemComparisonError.uuid
        clone._instantiationDatetime = self.operatingSystemComparisonError.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemComparisonError.lastModificationDatetime
        assert clone == self.operatingSystemComparisonError
        assert self.operatingSystemComparisonError.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemComparisonError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemComparisonError(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemComparisonError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemComparisonError.to_dict()) == True
        assert target.checksum == self.operatingSystemComparisonError.checksum
