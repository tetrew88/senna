"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageComparisonErrors.systemStockageComparisonError import *

class Test_systemStockageComparisonError_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageComparisonError

            attribute:
                systemStockageComparisonError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageComparisonError(self, readOnly: bool = False):
        return SystemStockageComparisonError(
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
            eventType="systemStockageComparisonError",
            event="system stockage comparison error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageComparisonError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageComparisonError",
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
            self.systemStockageComparisonError = self.build_systemStockageComparisonError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageComparisonError.set_target_from_instance(source) == True
        assert self.systemStockageComparisonError.targetId == 55
        assert self.systemStockageComparisonError.targetClassUuid == source.uuid
        assert self.systemStockageComparisonError.targetComponentName == source.componentName
        assert self.systemStockageComparisonError.targetComponentType == source.componentType
        assert self.systemStockageComparisonError.targetSystemId == source.systemId
        assert self.systemStockageComparisonError.targetFolderPath == source.folderPath
        assert self.systemStockageComparisonError.targetFolderName == source.folderName
        assert self.systemStockageComparisonError.targetFolderSize == source.folderSize
        assert self.systemStockageComparisonError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageComparisonError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageComparisonError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageComparisonError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageComparisonError.treat() == True
        assert self.systemStockageComparisonError.processed == True
        assert self.systemStockageComparisonError.untreat() == True
        assert self.systemStockageComparisonError.processed == False

        assert self.systemStockageComparisonError.lock() == True
        assert self.systemStockageComparisonError.set_target_from_instance(source) == False
        assert self.systemStockageComparisonError.update({"targetId": 1}) == False
        assert self.systemStockageComparisonError.unlock() == True
        assert self.systemStockageComparisonError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageComparisonError
        except SystemStockageComparisonError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageError):
            raise self.systemStockageComparisonError
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageComparisonError
        with self.assertRaises(FolderComparisonError):
            raise self.systemStockageComparisonError
        with self.assertRaises(FolderError):
            raise self.systemStockageComparisonError
        with self.assertRaises(FolderEvent):
            raise self.systemStockageComparisonError
        with self.assertRaises(SystemComponentComparisonError):
            raise self.systemStockageComparisonError
        with self.assertRaises(SystemComponentError):
            raise self.systemStockageComparisonError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageComparisonError
        with self.assertRaises(ClassComparisonError):
            raise self.systemStockageComparisonError
        with self.assertRaises(ClassComparisonEvent):
            raise self.systemStockageComparisonError
        with self.assertRaises(ClassError):
            raise self.systemStockageComparisonError
        with self.assertRaises(ClassEvent):
            raise self.systemStockageComparisonError
        with self.assertRaises(Error):
            raise self.systemStockageComparisonError
        with self.assertRaises(Event):
            raise self.systemStockageComparisonError
        with self.assertRaises(Exception):
            raise self.systemStockageComparisonError

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageComparisonError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageComparisonError.__init_from_bytes__(received.to_bytes())
                received = SystemStockageComparisonError.__init_from_json__(received.to_json())

        assert received == self.systemStockageComparisonError
        assert received.checksum == self.systemStockageComparisonError.checksum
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

        target = SystemStockageComparisonError(readOnly=False)
        assert target.from_bytes(self.systemStockageComparisonError.to_bytes()) == True
        assert target == self.systemStockageComparisonError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageComparisonError.to_dict()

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
            alteredSystemStockageComparisonError = SystemStockageComparisonError(readOnly=False)
            assert alteredSystemStockageComparisonError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageComparisonError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageComparisonError.clone(readOnly=False)
        assert clone != self.systemStockageComparisonError

        clone._uuid = self.systemStockageComparisonError.uuid
        clone._instantiationDatetime = self.systemStockageComparisonError.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageComparisonError.lastModificationDatetime
        assert clone == self.systemStockageComparisonError
        assert self.systemStockageComparisonError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageComparisonError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageComparisonError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageComparisonError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageComparisonError.to_dict()) == True
        assert target.checksum == self.systemStockageComparisonError.checksum
