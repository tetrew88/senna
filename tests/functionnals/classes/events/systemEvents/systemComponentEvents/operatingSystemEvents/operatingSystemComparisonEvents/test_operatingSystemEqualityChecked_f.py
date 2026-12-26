"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemComparisonEvents.operatingSystemEqualityChecked import *

class Test_operatingSystemEqualityChecked_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemEqualityChecked

            attribute:
                operatingSystemEqualityChecked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemEqualityChecked(self, readOnly: bool = False):
        return OperatingSystemEqualityChecked(
            id=1,
            isEqual=False,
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
            eventType="operatingSystemEqualityChecked",
            event="operating system equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemEqualityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemEqualityChecked",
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
            self.operatingSystemEqualityChecked = self.build_operatingSystemEqualityChecked()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemEqualityChecked.set_target_from_instance(source) == True
        assert self.operatingSystemEqualityChecked.targetId == 55
        assert self.operatingSystemEqualityChecked.targetClassUuid == source.uuid
        assert self.operatingSystemEqualityChecked.targetComponentName == source.componentName
        assert self.operatingSystemEqualityChecked.targetComponentType == source.componentType
        assert self.operatingSystemEqualityChecked.targetSystemId == source.systemId
        assert self.operatingSystemEqualityChecked.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemEqualityChecked.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemEqualityChecked.treat() == True
        assert self.operatingSystemEqualityChecked.processed == True
        assert self.operatingSystemEqualityChecked.untreat() == True
        assert self.operatingSystemEqualityChecked.processed == False

        assert self.operatingSystemEqualityChecked.lock() == True
        assert self.operatingSystemEqualityChecked.set_target_from_instance(source) == False
        assert self.operatingSystemEqualityChecked.update({"targetId": 1}) == False
        assert self.operatingSystemEqualityChecked.unlock() == True
        assert self.operatingSystemEqualityChecked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemEqualityChecked
        except OperatingSystemEqualityChecked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemComparisonEvent):
            raise self.operatingSystemEqualityChecked
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemEqualityChecked
        with self.assertRaises(SystemComponentEqualityChecked):
            raise self.operatingSystemEqualityChecked
        with self.assertRaises(SystemComponentComparisonEvent):
            raise self.operatingSystemEqualityChecked
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemEqualityChecked
        with self.assertRaises(ClassComparisonEvent):
            raise self.operatingSystemEqualityChecked
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemEqualityChecked
        with self.assertRaises(Event):
            raise self.operatingSystemEqualityChecked
        with self.assertRaises(Exception):
            raise self.operatingSystemEqualityChecked

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemEqualityChecked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemEqualityChecked.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemEqualityChecked.__init_from_json__(received.to_json())

        assert received == self.operatingSystemEqualityChecked
        assert received.checksum == self.operatingSystemEqualityChecked.checksum
        assert received.isEqual == False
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

        target = OperatingSystemEqualityChecked(readOnly=False)
        assert target.from_bytes(self.operatingSystemEqualityChecked.to_bytes()) == True
        assert target == self.operatingSystemEqualityChecked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemEqualityChecked.to_dict()

        for key, alteredValue in [
            ("isEqual", True),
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
            alteredOperatingSystemEqualityChecked = OperatingSystemEqualityChecked(readOnly=False)
            assert alteredOperatingSystemEqualityChecked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemEqualityChecked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemEqualityChecked.clone(readOnly=False)
        assert clone != self.operatingSystemEqualityChecked

        clone._uuid = self.operatingSystemEqualityChecked.uuid
        clone._instantiationDatetime = self.operatingSystemEqualityChecked.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemEqualityChecked.lastModificationDatetime
        assert clone == self.operatingSystemEqualityChecked
        assert self.operatingSystemEqualityChecked.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemEqualityChecked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemEqualityChecked(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemEqualityChecked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemEqualityChecked.to_dict()) == True
        assert target.checksum == self.operatingSystemEqualityChecked.checksum
