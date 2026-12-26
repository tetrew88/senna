"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedRefreshSystemStockage import *

class Test_failedRefreshSystemStockage_f(unittest.TestCase):
    """
        functional testing class of the FailedRefreshSystemStockage

            attribute:
                failedRefreshSystemStockage: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedRefreshSystemStockage(self, readOnly: bool = False):
        return FailedRefreshSystemStockage(
            id=1,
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
            eventType="failedRefreshSystemStockage",
            event="failed refresh system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRefreshSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRefreshSystemStockage",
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
            self.failedRefreshSystemStockage = self.build_failedRefreshSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedRefreshSystemStockage.set_target_from_instance(source) == True
        assert self.failedRefreshSystemStockage.targetId == 55
        assert self.failedRefreshSystemStockage.targetClassUuid == source.uuid
        assert self.failedRefreshSystemStockage.targetComponentName == source.componentName
        assert self.failedRefreshSystemStockage.targetComponentType == source.componentType
        assert self.failedRefreshSystemStockage.targetSystemId == source.systemId
        assert self.failedRefreshSystemStockage.targetFolderPath == source.folderPath
        assert self.failedRefreshSystemStockage.targetFolderName == source.folderName
        assert self.failedRefreshSystemStockage.targetFolderSize == source.folderSize
        assert self.failedRefreshSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedRefreshSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedRefreshSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedRefreshSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedRefreshSystemStockage.treat() == True
        assert self.failedRefreshSystemStockage.processed == True
        assert self.failedRefreshSystemStockage.untreat() == True
        assert self.failedRefreshSystemStockage.processed == False

        assert self.failedRefreshSystemStockage.lock() == True
        assert self.failedRefreshSystemStockage.set_target_from_instance(source) == False
        assert self.failedRefreshSystemStockage.update({"targetId": 1}) == False
        assert self.failedRefreshSystemStockage.unlock() == True
        assert self.failedRefreshSystemStockage.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedRefreshSystemStockage
        except FailedRefreshSystemStockage as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageLifeCycleError):
            raise self.failedRefreshSystemStockage
        with self.assertRaises(SystemStockageError):
            raise self.failedRefreshSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise self.failedRefreshSystemStockage
        with self.assertRaises(FolderLifeCycleError):
            raise self.failedRefreshSystemStockage
        with self.assertRaises(FolderError):
            raise self.failedRefreshSystemStockage
        with self.assertRaises(FolderEvent):
            raise self.failedRefreshSystemStockage
        with self.assertRaises(FailedRefreshSystemComponent):
            raise self.failedRefreshSystemStockage
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedRefreshSystemStockage
        with self.assertRaises(SystemComponentError):
            raise self.failedRefreshSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise self.failedRefreshSystemStockage
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedRefreshSystemStockage
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedRefreshSystemStockage
        with self.assertRaises(ClassError):
            raise self.failedRefreshSystemStockage
        with self.assertRaises(ClassEvent):
            raise self.failedRefreshSystemStockage
        with self.assertRaises(Error):
            raise self.failedRefreshSystemStockage
        with self.assertRaises(Event):
            raise self.failedRefreshSystemStockage
        with self.assertRaises(Exception):
            raise self.failedRefreshSystemStockage

    def test_scenario_serialization_pipeline(self):
        received = self.failedRefreshSystemStockage

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedRefreshSystemStockage.__init_from_bytes__(received.to_bytes())
                received = FailedRefreshSystemStockage.__init_from_json__(received.to_json())

        assert received == self.failedRefreshSystemStockage
        assert received.checksum == self.failedRefreshSystemStockage.checksum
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

        target = FailedRefreshSystemStockage(readOnly=False)
        assert target.from_bytes(self.failedRefreshSystemStockage.to_bytes()) == True
        assert target == self.failedRefreshSystemStockage

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedRefreshSystemStockage.to_dict()

        for key, alteredValue in [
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
            alteredFailedRefreshSystemStockage = FailedRefreshSystemStockage(readOnly=False)
            assert alteredFailedRefreshSystemStockage.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedRefreshSystemStockage.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedRefreshSystemStockage.clone(readOnly=False)
        assert clone != self.failedRefreshSystemStockage

        clone._uuid = self.failedRefreshSystemStockage.uuid
        clone._instantiationDatetime = self.failedRefreshSystemStockage.instantiationDatetime
        clone._lastModificationDatetime = self.failedRefreshSystemStockage.lastModificationDatetime
        assert clone == self.failedRefreshSystemStockage
        assert self.failedRefreshSystemStockage.diff(clone) == {}

        clone.targetId = 88
        assert self.failedRefreshSystemStockage.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedRefreshSystemStockage(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedRefreshSystemStockage.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedRefreshSystemStockage.to_dict()) == True
        assert target.checksum == self.failedRefreshSystemStockage.checksum
