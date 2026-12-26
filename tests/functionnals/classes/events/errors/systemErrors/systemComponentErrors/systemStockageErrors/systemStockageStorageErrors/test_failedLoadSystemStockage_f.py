"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.failedLoadSystemStockage import *

class Test_failedLoadSystemStockage_f(unittest.TestCase):
    """
        functional testing class of the FailedLoadSystemStockage

            attribute:
                failedLoadSystemStockage: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedLoadSystemStockage(self, readOnly: bool = False):
        return FailedLoadSystemStockage(
            id=1,
            storageName="test storage",
            storageAction="saved",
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
            eventType="failedLoadSystemStockage",
            event="failed load system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedLoadSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedLoadSystemStockage",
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
            self.failedLoadSystemStockage = self.build_failedLoadSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedLoadSystemStockage.set_target_from_instance(source) == True
        assert self.failedLoadSystemStockage.targetId == 55
        assert self.failedLoadSystemStockage.targetClassUuid == source.uuid
        assert self.failedLoadSystemStockage.targetComponentName == source.componentName
        assert self.failedLoadSystemStockage.targetComponentType == source.componentType
        assert self.failedLoadSystemStockage.targetSystemId == source.systemId
        assert self.failedLoadSystemStockage.targetFolderPath == source.folderPath
        assert self.failedLoadSystemStockage.targetFolderName == source.folderName
        assert self.failedLoadSystemStockage.targetFolderSize == source.folderSize
        assert self.failedLoadSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedLoadSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedLoadSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedLoadSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedLoadSystemStockage.treat() == True
        assert self.failedLoadSystemStockage.processed == True
        assert self.failedLoadSystemStockage.untreat() == True
        assert self.failedLoadSystemStockage.processed == False

        assert self.failedLoadSystemStockage.lock() == True
        assert self.failedLoadSystemStockage.set_target_from_instance(source) == False
        assert self.failedLoadSystemStockage.update({"targetId": 1}) == False
        assert self.failedLoadSystemStockage.unlock() == True
        assert self.failedLoadSystemStockage.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedLoadSystemStockage
        except FailedLoadSystemStockage as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageStorageError):
            raise self.failedLoadSystemStockage
        with self.assertRaises(SystemStockageError):
            raise self.failedLoadSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise self.failedLoadSystemStockage
        with self.assertRaises(FailedLoadFolder):
            raise self.failedLoadSystemStockage
        with self.assertRaises(FolderStorageError):
            raise self.failedLoadSystemStockage
        with self.assertRaises(FolderError):
            raise self.failedLoadSystemStockage
        with self.assertRaises(FolderEvent):
            raise self.failedLoadSystemStockage
        with self.assertRaises(FailedLoadSystemComponent):
            raise self.failedLoadSystemStockage
        with self.assertRaises(SystemComponentStorageError):
            raise self.failedLoadSystemStockage
        with self.assertRaises(SystemComponentError):
            raise self.failedLoadSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise self.failedLoadSystemStockage
        with self.assertRaises(ClassStorageError):
            raise self.failedLoadSystemStockage
        with self.assertRaises(ClassStorageEvent):
            raise self.failedLoadSystemStockage
        with self.assertRaises(ClassError):
            raise self.failedLoadSystemStockage
        with self.assertRaises(ClassEvent):
            raise self.failedLoadSystemStockage
        with self.assertRaises(Error):
            raise self.failedLoadSystemStockage
        with self.assertRaises(Event):
            raise self.failedLoadSystemStockage
        with self.assertRaises(Exception):
            raise self.failedLoadSystemStockage

    def test_scenario_serialization_pipeline(self):
        received = self.failedLoadSystemStockage

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedLoadSystemStockage.__init_from_bytes__(received.to_bytes())
                received = FailedLoadSystemStockage.__init_from_json__(received.to_json())

        assert received == self.failedLoadSystemStockage
        assert received.checksum == self.failedLoadSystemStockage.checksum
        assert received.storageName == "test storage"
        assert received.storageAction == "saved"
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

        target = FailedLoadSystemStockage(readOnly=False)
        assert target.from_bytes(self.failedLoadSystemStockage.to_bytes()) == True
        assert target == self.failedLoadSystemStockage

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedLoadSystemStockage.to_dict()

        for key, alteredValue in [
            ("storageName", "new storage"),
            ("storageAction", "loaded"),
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
            alteredFailedLoadSystemStockage = FailedLoadSystemStockage(readOnly=False)
            assert alteredFailedLoadSystemStockage.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedLoadSystemStockage.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedLoadSystemStockage.clone(readOnly=False)
        assert clone != self.failedLoadSystemStockage

        clone._uuid = self.failedLoadSystemStockage.uuid
        clone._instantiationDatetime = self.failedLoadSystemStockage.instantiationDatetime
        clone._lastModificationDatetime = self.failedLoadSystemStockage.lastModificationDatetime
        assert clone == self.failedLoadSystemStockage
        assert self.failedLoadSystemStockage.diff(clone) == {}

        clone.targetId = 88
        assert self.failedLoadSystemStockage.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedLoadSystemStockage(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedLoadSystemStockage.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedLoadSystemStockage.to_dict()) == True
        assert target.checksum == self.failedLoadSystemStockage.checksum
