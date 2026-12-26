"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageComparisonEvents.systemStockageDiffChecked import *

class Test_systemStockageDiffChecked_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageDiffChecked

            attribute:
                systemStockageDiffChecked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageDiffChecked(self, readOnly: bool = False):
        return SystemStockageDiffChecked(
            id=1,
            differences={"description": {"old": "a", "new": "b"}},
            isEqual=False,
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
            eventType="systemStockageDiffChecked",
            event="system stockage diff checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageDiffChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageDiffChecked",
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
            self.systemStockageDiffChecked = self.build_systemStockageDiffChecked()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageDiffChecked.set_target_from_instance(source) == True
        assert self.systemStockageDiffChecked.targetId == 55
        assert self.systemStockageDiffChecked.targetClassUuid == source.uuid
        assert self.systemStockageDiffChecked.targetComponentName == source.componentName
        assert self.systemStockageDiffChecked.targetComponentType == source.componentType
        assert self.systemStockageDiffChecked.targetSystemId == source.systemId
        assert self.systemStockageDiffChecked.targetFolderPath == source.folderPath
        assert self.systemStockageDiffChecked.targetFolderName == source.folderName
        assert self.systemStockageDiffChecked.targetFolderSize == source.folderSize
        assert self.systemStockageDiffChecked.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageDiffChecked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageDiffChecked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageDiffChecked.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageDiffChecked.treat() == True
        assert self.systemStockageDiffChecked.processed == True
        assert self.systemStockageDiffChecked.untreat() == True
        assert self.systemStockageDiffChecked.processed == False

        assert self.systemStockageDiffChecked.lock() == True
        assert self.systemStockageDiffChecked.set_target_from_instance(source) == False
        assert self.systemStockageDiffChecked.update({"targetId": 1}) == False
        assert self.systemStockageDiffChecked.unlock() == True
        assert self.systemStockageDiffChecked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageDiffChecked
        except SystemStockageDiffChecked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageComparisonEvent):
            raise self.systemStockageDiffChecked
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageDiffChecked
        with self.assertRaises(FolderDiffChecked):
            raise self.systemStockageDiffChecked
        with self.assertRaises(FolderComparisonEvent):
            raise self.systemStockageDiffChecked
        with self.assertRaises(FolderEvent):
            raise self.systemStockageDiffChecked
        with self.assertRaises(SystemComponentDiffChecked):
            raise self.systemStockageDiffChecked
        with self.assertRaises(SystemComponentComparisonEvent):
            raise self.systemStockageDiffChecked
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageDiffChecked
        with self.assertRaises(ClassComparisonEvent):
            raise self.systemStockageDiffChecked
        with self.assertRaises(ClassEvent):
            raise self.systemStockageDiffChecked
        with self.assertRaises(Event):
            raise self.systemStockageDiffChecked
        with self.assertRaises(Exception):
            raise self.systemStockageDiffChecked

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageDiffChecked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageDiffChecked.__init_from_bytes__(received.to_bytes())
                received = SystemStockageDiffChecked.__init_from_json__(received.to_json())

        assert received == self.systemStockageDiffChecked
        assert received.checksum == self.systemStockageDiffChecked.checksum
        assert received.differences == {"description": {"old": "a", "new": "b"}}
        assert received.isEqual == False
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

        target = SystemStockageDiffChecked(readOnly=False)
        assert target.from_bytes(self.systemStockageDiffChecked.to_bytes()) == True
        assert target == self.systemStockageDiffChecked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageDiffChecked.to_dict()

        for key, alteredValue in [
            ("differences", {"tags": {"old": ["a"], "new": ["b"]}}),
            ("isEqual", True),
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
            alteredSystemStockageDiffChecked = SystemStockageDiffChecked(readOnly=False)
            assert alteredSystemStockageDiffChecked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageDiffChecked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageDiffChecked.clone(readOnly=False)
        assert clone != self.systemStockageDiffChecked

        clone._uuid = self.systemStockageDiffChecked.uuid
        clone._instantiationDatetime = self.systemStockageDiffChecked.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageDiffChecked.lastModificationDatetime
        assert clone == self.systemStockageDiffChecked
        assert self.systemStockageDiffChecked.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageDiffChecked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageDiffChecked(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageDiffChecked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageDiffChecked.to_dict()) == True
        assert target.checksum == self.systemStockageDiffChecked.checksum
