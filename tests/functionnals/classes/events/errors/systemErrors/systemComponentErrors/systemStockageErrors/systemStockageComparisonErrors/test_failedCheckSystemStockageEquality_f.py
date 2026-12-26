"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageComparisonErrors.failedCheckSystemStockageEquality import *

class Test_failedCheckSystemStockageEquality_f(unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemStockageEquality

            attribute:
                failedCheckSystemStockageEquality: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCheckSystemStockageEquality(self, readOnly: bool = False):
        return FailedCheckSystemStockageEquality(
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
            eventType="failedCheckSystemStockageEquality",
            event="failed check system stockage equality",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemStockageEquality",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemStockageEquality",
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
            self.failedCheckSystemStockageEquality = self.build_failedCheckSystemStockageEquality()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCheckSystemStockageEquality.set_target_from_instance(source) == True
        assert self.failedCheckSystemStockageEquality.targetId == 55
        assert self.failedCheckSystemStockageEquality.targetClassUuid == source.uuid
        assert self.failedCheckSystemStockageEquality.targetComponentName == source.componentName
        assert self.failedCheckSystemStockageEquality.targetComponentType == source.componentType
        assert self.failedCheckSystemStockageEquality.targetSystemId == source.systemId
        assert self.failedCheckSystemStockageEquality.targetFolderPath == source.folderPath
        assert self.failedCheckSystemStockageEquality.targetFolderName == source.folderName
        assert self.failedCheckSystemStockageEquality.targetFolderSize == source.folderSize
        assert self.failedCheckSystemStockageEquality.targetFolderFileCount == source.folderFileCount
        assert self.failedCheckSystemStockageEquality.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckSystemStockageEquality.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckSystemStockageEquality.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedCheckSystemStockageEquality.treat() == True
        assert self.failedCheckSystemStockageEquality.processed == True
        assert self.failedCheckSystemStockageEquality.untreat() == True
        assert self.failedCheckSystemStockageEquality.processed == False

        assert self.failedCheckSystemStockageEquality.lock() == True
        assert self.failedCheckSystemStockageEquality.set_target_from_instance(source) == False
        assert self.failedCheckSystemStockageEquality.update({"targetId": 1}) == False
        assert self.failedCheckSystemStockageEquality.unlock() == True
        assert self.failedCheckSystemStockageEquality.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCheckSystemStockageEquality
        except FailedCheckSystemStockageEquality as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageComparisonError):
            raise self.failedCheckSystemStockageEquality
        with self.assertRaises(SystemStockageError):
            raise self.failedCheckSystemStockageEquality
        with self.assertRaises(SystemStockageEvent):
            raise self.failedCheckSystemStockageEquality
        with self.assertRaises(FailedCheckFolderEquality):
            raise self.failedCheckSystemStockageEquality
        with self.assertRaises(FolderComparisonError):
            raise self.failedCheckSystemStockageEquality
        with self.assertRaises(FolderError):
            raise self.failedCheckSystemStockageEquality
        with self.assertRaises(FolderEvent):
            raise self.failedCheckSystemStockageEquality
        with self.assertRaises(FailedCheckSystemComponentEquality):
            raise self.failedCheckSystemStockageEquality
        with self.assertRaises(SystemComponentComparisonError):
            raise self.failedCheckSystemStockageEquality
        with self.assertRaises(SystemComponentError):
            raise self.failedCheckSystemStockageEquality
        with self.assertRaises(SystemComponentEvent):
            raise self.failedCheckSystemStockageEquality
        with self.assertRaises(ClassComparisonError):
            raise self.failedCheckSystemStockageEquality
        with self.assertRaises(ClassComparisonEvent):
            raise self.failedCheckSystemStockageEquality
        with self.assertRaises(ClassError):
            raise self.failedCheckSystemStockageEquality
        with self.assertRaises(ClassEvent):
            raise self.failedCheckSystemStockageEquality
        with self.assertRaises(Error):
            raise self.failedCheckSystemStockageEquality
        with self.assertRaises(Event):
            raise self.failedCheckSystemStockageEquality
        with self.assertRaises(Exception):
            raise self.failedCheckSystemStockageEquality

    def test_scenario_serialization_pipeline(self):
        received = self.failedCheckSystemStockageEquality

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCheckSystemStockageEquality.__init_from_bytes__(received.to_bytes())
                received = FailedCheckSystemStockageEquality.__init_from_json__(received.to_json())

        assert received == self.failedCheckSystemStockageEquality
        assert received.checksum == self.failedCheckSystemStockageEquality.checksum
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

        target = FailedCheckSystemStockageEquality(readOnly=False)
        assert target.from_bytes(self.failedCheckSystemStockageEquality.to_bytes()) == True
        assert target == self.failedCheckSystemStockageEquality

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCheckSystemStockageEquality.to_dict()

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
            alteredFailedCheckSystemStockageEquality = FailedCheckSystemStockageEquality(readOnly=False)
            assert alteredFailedCheckSystemStockageEquality.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCheckSystemStockageEquality.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCheckSystemStockageEquality.clone(readOnly=False)
        assert clone != self.failedCheckSystemStockageEquality

        clone._uuid = self.failedCheckSystemStockageEquality.uuid
        clone._instantiationDatetime = self.failedCheckSystemStockageEquality.instantiationDatetime
        clone._lastModificationDatetime = self.failedCheckSystemStockageEquality.lastModificationDatetime
        assert clone == self.failedCheckSystemStockageEquality
        assert self.failedCheckSystemStockageEquality.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCheckSystemStockageEquality.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCheckSystemStockageEquality(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCheckSystemStockageEquality.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCheckSystemStockageEquality.to_dict()) == True
        assert target.checksum == self.failedCheckSystemStockageEquality.checksum
