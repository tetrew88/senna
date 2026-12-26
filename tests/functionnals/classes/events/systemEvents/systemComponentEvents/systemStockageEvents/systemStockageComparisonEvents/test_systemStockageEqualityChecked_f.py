"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageComparisonEvents.systemStockageEqualityChecked import *

class Test_systemStockageEqualityChecked_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageEqualityChecked

            attribute:
                systemStockageEqualityChecked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageEqualityChecked(self, readOnly: bool = False):
        return SystemStockageEqualityChecked(
            id=1,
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
            eventType="systemStockageEqualityChecked",
            event="system stockage equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageEqualityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageEqualityChecked",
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
            self.systemStockageEqualityChecked = self.build_systemStockageEqualityChecked()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageEqualityChecked.set_target_from_instance(source) == True
        assert self.systemStockageEqualityChecked.targetId == 55
        assert self.systemStockageEqualityChecked.targetClassUuid == source.uuid
        assert self.systemStockageEqualityChecked.targetComponentName == source.componentName
        assert self.systemStockageEqualityChecked.targetComponentType == source.componentType
        assert self.systemStockageEqualityChecked.targetSystemId == source.systemId
        assert self.systemStockageEqualityChecked.targetFolderPath == source.folderPath
        assert self.systemStockageEqualityChecked.targetFolderName == source.folderName
        assert self.systemStockageEqualityChecked.targetFolderSize == source.folderSize
        assert self.systemStockageEqualityChecked.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageEqualityChecked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageEqualityChecked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageEqualityChecked.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageEqualityChecked.treat() == True
        assert self.systemStockageEqualityChecked.processed == True
        assert self.systemStockageEqualityChecked.untreat() == True
        assert self.systemStockageEqualityChecked.processed == False

        assert self.systemStockageEqualityChecked.lock() == True
        assert self.systemStockageEqualityChecked.set_target_from_instance(source) == False
        assert self.systemStockageEqualityChecked.update({"targetId": 1}) == False
        assert self.systemStockageEqualityChecked.unlock() == True
        assert self.systemStockageEqualityChecked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageEqualityChecked
        except SystemStockageEqualityChecked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageComparisonEvent):
            raise self.systemStockageEqualityChecked
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageEqualityChecked
        with self.assertRaises(FolderEqualityChecked):
            raise self.systemStockageEqualityChecked
        with self.assertRaises(FolderComparisonEvent):
            raise self.systemStockageEqualityChecked
        with self.assertRaises(FolderEvent):
            raise self.systemStockageEqualityChecked
        with self.assertRaises(SystemComponentEqualityChecked):
            raise self.systemStockageEqualityChecked
        with self.assertRaises(SystemComponentComparisonEvent):
            raise self.systemStockageEqualityChecked
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageEqualityChecked
        with self.assertRaises(ClassComparisonEvent):
            raise self.systemStockageEqualityChecked
        with self.assertRaises(ClassEvent):
            raise self.systemStockageEqualityChecked
        with self.assertRaises(Event):
            raise self.systemStockageEqualityChecked
        with self.assertRaises(Exception):
            raise self.systemStockageEqualityChecked

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageEqualityChecked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageEqualityChecked.__init_from_bytes__(received.to_bytes())
                received = SystemStockageEqualityChecked.__init_from_json__(received.to_json())

        assert received == self.systemStockageEqualityChecked
        assert received.checksum == self.systemStockageEqualityChecked.checksum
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

        target = SystemStockageEqualityChecked(readOnly=False)
        assert target.from_bytes(self.systemStockageEqualityChecked.to_bytes()) == True
        assert target == self.systemStockageEqualityChecked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageEqualityChecked.to_dict()

        for key, alteredValue in [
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
            alteredSystemStockageEqualityChecked = SystemStockageEqualityChecked(readOnly=False)
            assert alteredSystemStockageEqualityChecked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageEqualityChecked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageEqualityChecked.clone(readOnly=False)
        assert clone != self.systemStockageEqualityChecked

        clone._uuid = self.systemStockageEqualityChecked.uuid
        clone._instantiationDatetime = self.systemStockageEqualityChecked.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageEqualityChecked.lastModificationDatetime
        assert clone == self.systemStockageEqualityChecked
        assert self.systemStockageEqualityChecked.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageEqualityChecked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageEqualityChecked(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageEqualityChecked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageEqualityChecked.to_dict()) == True
        assert target.checksum == self.systemStockageEqualityChecked.checksum
