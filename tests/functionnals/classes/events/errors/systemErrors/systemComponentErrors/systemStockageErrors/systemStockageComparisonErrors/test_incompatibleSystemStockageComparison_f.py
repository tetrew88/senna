"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageComparisonErrors.incompatibleSystemStockageComparison import *

class Test_incompatibleSystemStockageComparison_f(unittest.TestCase):
    """
        functional testing class of the IncompatibleSystemStockageComparison

            attribute:
                incompatibleSystemStockageComparison: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_incompatibleSystemStockageComparison(self, readOnly: bool = False):
        return IncompatibleSystemStockageComparison(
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
            eventType="incompatibleSystemStockageComparison",
            event="incompatible system stockage comparison",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="IncompatibleSystemStockageComparison",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="IncompatibleSystemStockageComparison",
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
            self.incompatibleSystemStockageComparison = self.build_incompatibleSystemStockageComparison()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.incompatibleSystemStockageComparison.set_target_from_instance(source) == True
        assert self.incompatibleSystemStockageComparison.targetId == 55
        assert self.incompatibleSystemStockageComparison.targetClassUuid == source.uuid
        assert self.incompatibleSystemStockageComparison.targetComponentName == source.componentName
        assert self.incompatibleSystemStockageComparison.targetComponentType == source.componentType
        assert self.incompatibleSystemStockageComparison.targetSystemId == source.systemId
        assert self.incompatibleSystemStockageComparison.targetFolderPath == source.folderPath
        assert self.incompatibleSystemStockageComparison.targetFolderName == source.folderName
        assert self.incompatibleSystemStockageComparison.targetFolderSize == source.folderSize
        assert self.incompatibleSystemStockageComparison.targetFolderFileCount == source.folderFileCount
        assert self.incompatibleSystemStockageComparison.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.incompatibleSystemStockageComparison.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.incompatibleSystemStockageComparison.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.incompatibleSystemStockageComparison.treat() == True
        assert self.incompatibleSystemStockageComparison.processed == True
        assert self.incompatibleSystemStockageComparison.untreat() == True
        assert self.incompatibleSystemStockageComparison.processed == False

        assert self.incompatibleSystemStockageComparison.lock() == True
        assert self.incompatibleSystemStockageComparison.set_target_from_instance(source) == False
        assert self.incompatibleSystemStockageComparison.update({"targetId": 1}) == False
        assert self.incompatibleSystemStockageComparison.unlock() == True
        assert self.incompatibleSystemStockageComparison.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.incompatibleSystemStockageComparison
        except IncompatibleSystemStockageComparison as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageComparisonError):
            raise self.incompatibleSystemStockageComparison
        with self.assertRaises(SystemStockageError):
            raise self.incompatibleSystemStockageComparison
        with self.assertRaises(SystemStockageEvent):
            raise self.incompatibleSystemStockageComparison
        with self.assertRaises(IncompatibleFolderComparison):
            raise self.incompatibleSystemStockageComparison
        with self.assertRaises(FolderComparisonError):
            raise self.incompatibleSystemStockageComparison
        with self.assertRaises(FolderError):
            raise self.incompatibleSystemStockageComparison
        with self.assertRaises(FolderEvent):
            raise self.incompatibleSystemStockageComparison
        with self.assertRaises(IncompatibleSystemComponentComparison):
            raise self.incompatibleSystemStockageComparison
        with self.assertRaises(SystemComponentComparisonError):
            raise self.incompatibleSystemStockageComparison
        with self.assertRaises(SystemComponentError):
            raise self.incompatibleSystemStockageComparison
        with self.assertRaises(SystemComponentEvent):
            raise self.incompatibleSystemStockageComparison
        with self.assertRaises(ClassComparisonError):
            raise self.incompatibleSystemStockageComparison
        with self.assertRaises(ClassComparisonEvent):
            raise self.incompatibleSystemStockageComparison
        with self.assertRaises(ClassError):
            raise self.incompatibleSystemStockageComparison
        with self.assertRaises(ClassEvent):
            raise self.incompatibleSystemStockageComparison
        with self.assertRaises(Error):
            raise self.incompatibleSystemStockageComparison
        with self.assertRaises(Event):
            raise self.incompatibleSystemStockageComparison
        with self.assertRaises(Exception):
            raise self.incompatibleSystemStockageComparison

    def test_scenario_serialization_pipeline(self):
        received = self.incompatibleSystemStockageComparison

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = IncompatibleSystemStockageComparison.__init_from_bytes__(received.to_bytes())
                received = IncompatibleSystemStockageComparison.__init_from_json__(received.to_json())

        assert received == self.incompatibleSystemStockageComparison
        assert received.checksum == self.incompatibleSystemStockageComparison.checksum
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

        target = IncompatibleSystemStockageComparison(readOnly=False)
        assert target.from_bytes(self.incompatibleSystemStockageComparison.to_bytes()) == True
        assert target == self.incompatibleSystemStockageComparison

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.incompatibleSystemStockageComparison.to_dict()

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
            alteredIncompatibleSystemStockageComparison = IncompatibleSystemStockageComparison(readOnly=False)
            assert alteredIncompatibleSystemStockageComparison.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredIncompatibleSystemStockageComparison.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.incompatibleSystemStockageComparison.clone(readOnly=False)
        assert clone != self.incompatibleSystemStockageComparison

        clone._uuid = self.incompatibleSystemStockageComparison.uuid
        clone._instantiationDatetime = self.incompatibleSystemStockageComparison.instantiationDatetime
        clone._lastModificationDatetime = self.incompatibleSystemStockageComparison.lastModificationDatetime
        assert clone == self.incompatibleSystemStockageComparison
        assert self.incompatibleSystemStockageComparison.diff(clone) == {}

        clone.targetId = 88
        assert self.incompatibleSystemStockageComparison.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = IncompatibleSystemStockageComparison(readOnly=False)
        checksum = target.checksum
        corrupted = self.incompatibleSystemStockageComparison.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.incompatibleSystemStockageComparison.to_dict()) == True
        assert target.checksum == self.incompatibleSystemStockageComparison.checksum
