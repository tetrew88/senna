"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.failedUnregisterSystemStockage import *

class Test_failedUnregisterSystemStockage_f(unittest.TestCase):
    """
        functional testing class of the FailedUnregisterSystemStockage

            attribute:
                failedUnregisterSystemStockage: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUnregisterSystemStockage(self, readOnly: bool = False):
        return FailedUnregisterSystemStockage(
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
            eventType="failedUnregisterSystemStockage",
            event="failed unregister system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnregisterSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnregisterSystemStockage",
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
            self.failedUnregisterSystemStockage = self.build_failedUnregisterSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUnregisterSystemStockage.set_target_from_instance(source) == True
        assert self.failedUnregisterSystemStockage.targetId == 55
        assert self.failedUnregisterSystemStockage.targetClassUuid == source.uuid
        assert self.failedUnregisterSystemStockage.targetComponentName == source.componentName
        assert self.failedUnregisterSystemStockage.targetComponentType == source.componentType
        assert self.failedUnregisterSystemStockage.targetSystemId == source.systemId
        assert self.failedUnregisterSystemStockage.targetFolderPath == source.folderPath
        assert self.failedUnregisterSystemStockage.targetFolderName == source.folderName
        assert self.failedUnregisterSystemStockage.targetFolderSize == source.folderSize
        assert self.failedUnregisterSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedUnregisterSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUnregisterSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUnregisterSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedUnregisterSystemStockage.treat() == True
        assert self.failedUnregisterSystemStockage.processed == True
        assert self.failedUnregisterSystemStockage.untreat() == True
        assert self.failedUnregisterSystemStockage.processed == False

        assert self.failedUnregisterSystemStockage.lock() == True
        assert self.failedUnregisterSystemStockage.set_target_from_instance(source) == False
        assert self.failedUnregisterSystemStockage.update({"targetId": 1}) == False
        assert self.failedUnregisterSystemStockage.unlock() == True
        assert self.failedUnregisterSystemStockage.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUnregisterSystemStockage
        except FailedUnregisterSystemStockage as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageStorageError):
            raise self.failedUnregisterSystemStockage
        with self.assertRaises(SystemStockageError):
            raise self.failedUnregisterSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise self.failedUnregisterSystemStockage
        with self.assertRaises(FailedUnregisterFolder):
            raise self.failedUnregisterSystemStockage
        with self.assertRaises(FolderStorageError):
            raise self.failedUnregisterSystemStockage
        with self.assertRaises(FolderError):
            raise self.failedUnregisterSystemStockage
        with self.assertRaises(FolderEvent):
            raise self.failedUnregisterSystemStockage
        with self.assertRaises(FailedUnregisterSystemComponent):
            raise self.failedUnregisterSystemStockage
        with self.assertRaises(SystemComponentStorageError):
            raise self.failedUnregisterSystemStockage
        with self.assertRaises(SystemComponentError):
            raise self.failedUnregisterSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUnregisterSystemStockage
        with self.assertRaises(ClassStorageError):
            raise self.failedUnregisterSystemStockage
        with self.assertRaises(ClassStorageEvent):
            raise self.failedUnregisterSystemStockage
        with self.assertRaises(ClassError):
            raise self.failedUnregisterSystemStockage
        with self.assertRaises(ClassEvent):
            raise self.failedUnregisterSystemStockage
        with self.assertRaises(Error):
            raise self.failedUnregisterSystemStockage
        with self.assertRaises(Event):
            raise self.failedUnregisterSystemStockage
        with self.assertRaises(Exception):
            raise self.failedUnregisterSystemStockage

    def test_scenario_serialization_pipeline(self):
        received = self.failedUnregisterSystemStockage

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUnregisterSystemStockage.__init_from_bytes__(received.to_bytes())
                received = FailedUnregisterSystemStockage.__init_from_json__(received.to_json())

        assert received == self.failedUnregisterSystemStockage
        assert received.checksum == self.failedUnregisterSystemStockage.checksum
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

        target = FailedUnregisterSystemStockage(readOnly=False)
        assert target.from_bytes(self.failedUnregisterSystemStockage.to_bytes()) == True
        assert target == self.failedUnregisterSystemStockage

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUnregisterSystemStockage.to_dict()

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
            alteredFailedUnregisterSystemStockage = FailedUnregisterSystemStockage(readOnly=False)
            assert alteredFailedUnregisterSystemStockage.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUnregisterSystemStockage.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUnregisterSystemStockage.clone(readOnly=False)
        assert clone != self.failedUnregisterSystemStockage

        clone._uuid = self.failedUnregisterSystemStockage.uuid
        clone._instantiationDatetime = self.failedUnregisterSystemStockage.instantiationDatetime
        clone._lastModificationDatetime = self.failedUnregisterSystemStockage.lastModificationDatetime
        assert clone == self.failedUnregisterSystemStockage
        assert self.failedUnregisterSystemStockage.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUnregisterSystemStockage.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUnregisterSystemStockage(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUnregisterSystemStockage.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUnregisterSystemStockage.to_dict()) == True
        assert target.checksum == self.failedUnregisterSystemStockage.checksum
