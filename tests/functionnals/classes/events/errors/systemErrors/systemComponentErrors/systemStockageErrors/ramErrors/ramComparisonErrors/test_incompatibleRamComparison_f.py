"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramComparisonErrors.incompatibleRamComparison import *

class Test_incompatibleRamComparison_f(unittest.TestCase):
    """
        functional testing class of the IncompatibleRamComparison

            attribute:
                incompatibleRamComparison: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_incompatibleRamComparison(self, readOnly: bool = False):
        return IncompatibleRamComparison(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
            targetFolderPath="data/disk",
            targetFolderName="disk",
            targetFolderSize=100,
            targetFolderFileCount=12,
            targetStockageTotalMemory=1000,
            targetStockageAvailableMemory=750,
            targetStockageUsagePercentage=25.0,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="incompatibleRamComparison",
            event="incompatible ram comparison",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="IncompatibleRamComparison",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="IncompatibleRamComparison",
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
            self.incompatibleRamComparison = self.build_incompatibleRamComparison()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.incompatibleRamComparison.set_target_from_instance(source) == True
        assert self.incompatibleRamComparison.targetId == 55
        assert self.incompatibleRamComparison.targetClassUuid == source.uuid
        assert self.incompatibleRamComparison.targetComponentName == source.componentName
        assert self.incompatibleRamComparison.targetComponentType == source.componentType
        assert self.incompatibleRamComparison.targetSystemId == source.systemId
        assert self.incompatibleRamComparison.targetFolderPath == ""
        assert self.incompatibleRamComparison.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.incompatibleRamComparison.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.incompatibleRamComparison.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.incompatibleRamComparison.treat() == True
        assert self.incompatibleRamComparison.processed == True
        assert self.incompatibleRamComparison.untreat() == True
        assert self.incompatibleRamComparison.processed == False

        assert self.incompatibleRamComparison.lock() == True
        assert self.incompatibleRamComparison.set_target_from_instance(source) == False
        assert self.incompatibleRamComparison.update({"targetId": 1}) == False
        assert self.incompatibleRamComparison.unlock() == True
        assert self.incompatibleRamComparison.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.incompatibleRamComparison
        except IncompatibleRamComparison as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamComparisonError):
            raise self.incompatibleRamComparison
        with self.assertRaises(RamError):
            raise self.incompatibleRamComparison
        with self.assertRaises(RamEvent):
            raise self.incompatibleRamComparison
        with self.assertRaises(IncompatibleSystemStockageComparison):
            raise self.incompatibleRamComparison
        with self.assertRaises(SystemStockageComparisonError):
            raise self.incompatibleRamComparison
        with self.assertRaises(SystemStockageError):
            raise self.incompatibleRamComparison
        with self.assertRaises(SystemStockageEvent):
            raise self.incompatibleRamComparison
        with self.assertRaises(IncompatibleFolderComparison):
            raise self.incompatibleRamComparison
        with self.assertRaises(FolderComparisonError):
            raise self.incompatibleRamComparison
        with self.assertRaises(FolderError):
            raise self.incompatibleRamComparison
        with self.assertRaises(FolderEvent):
            raise self.incompatibleRamComparison
        with self.assertRaises(IncompatibleSystemComponentComparison):
            raise self.incompatibleRamComparison
        with self.assertRaises(SystemComponentComparisonError):
            raise self.incompatibleRamComparison
        with self.assertRaises(SystemComponentError):
            raise self.incompatibleRamComparison
        with self.assertRaises(SystemComponentEvent):
            raise self.incompatibleRamComparison
        with self.assertRaises(ClassComparisonError):
            raise self.incompatibleRamComparison
        with self.assertRaises(ClassComparisonEvent):
            raise self.incompatibleRamComparison
        with self.assertRaises(ClassError):
            raise self.incompatibleRamComparison
        with self.assertRaises(ClassEvent):
            raise self.incompatibleRamComparison
        with self.assertRaises(Error):
            raise self.incompatibleRamComparison
        with self.assertRaises(Event):
            raise self.incompatibleRamComparison
        with self.assertRaises(Exception):
            raise self.incompatibleRamComparison

    def test_scenario_serialization_pipeline(self):
        received = self.incompatibleRamComparison

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = IncompatibleRamComparison.__init_from_bytes__(received.to_bytes())
                received = IncompatibleRamComparison.__init_from_json__(received.to_json())

        assert received == self.incompatibleRamComparison
        assert received.checksum == self.incompatibleRamComparison.checksum
        assert received.comparedId == 50
        assert received.comparedClassUuid == "test-compared-uuid"
        assert received.comparedClassName == "TestCompared"
        assert received.comparedClassId == 14
        assert received.comparedClassCode == 320
        assert received.targetFolderPath == "data/disk"
        assert received.targetFolderName == "disk"
        assert received.targetFolderSize == 100
        assert received.targetFolderFileCount == 12
        assert received.targetStockageTotalMemory == 1000
        assert received.targetStockageAvailableMemory == 750
        assert received.targetStockageUsagePercentage == 25.0
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = IncompatibleRamComparison(readOnly=False)
        assert target.from_bytes(self.incompatibleRamComparison.to_bytes()) == True
        assert target == self.incompatibleRamComparison

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.incompatibleRamComparison.to_dict()

        for key, alteredValue in [
            ("comparedId", 51),
            ("comparedClassUuid", "new-compared-uuid"),
            ("comparedClassName", "NewCompared"),
            ("comparedClassId", 15),
            ("comparedClassCode", 321),
            ("targetFolderPath", "data/new"),
            ("targetFolderName", "new"),
            ("targetFolderSize", 200),
            ("targetFolderFileCount", 13),
            ("targetStockageTotalMemory", 2000),
            ("targetStockageAvailableMemory", 100),
            ("targetStockageUsagePercentage", 95.5),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredIncompatibleRamComparison = IncompatibleRamComparison(readOnly=False)
            assert alteredIncompatibleRamComparison.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredIncompatibleRamComparison.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.incompatibleRamComparison.clone(readOnly=False)
        assert clone != self.incompatibleRamComparison

        clone._uuid = self.incompatibleRamComparison.uuid
        clone._instantiationDatetime = self.incompatibleRamComparison.instantiationDatetime
        clone._lastModificationDatetime = self.incompatibleRamComparison.lastModificationDatetime
        assert clone == self.incompatibleRamComparison
        assert self.incompatibleRamComparison.diff(clone) == {}

        clone.targetId = 88
        assert self.incompatibleRamComparison.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = IncompatibleRamComparison(readOnly=False)
        checksum = target.checksum
        corrupted = self.incompatibleRamComparison.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.incompatibleRamComparison.to_dict()) == True
        assert target.checksum == self.incompatibleRamComparison.checksum
