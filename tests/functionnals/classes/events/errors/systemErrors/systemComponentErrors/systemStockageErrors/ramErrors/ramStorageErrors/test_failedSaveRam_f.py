"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.failedSaveRam import *

class Test_failedSaveRam_f(unittest.TestCase):
    """
        functional testing class of the FailedSaveRam

            attribute:
                failedSaveRam: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedSaveRam(self, readOnly: bool = False):
        return FailedSaveRam(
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
            eventType="failedSaveRam",
            event="failed save ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSaveRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSaveRam",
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
            self.failedSaveRam = self.build_failedSaveRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedSaveRam.set_target_from_instance(source) == True
        assert self.failedSaveRam.targetId == 55
        assert self.failedSaveRam.targetClassUuid == source.uuid
        assert self.failedSaveRam.targetComponentName == source.componentName
        assert self.failedSaveRam.targetComponentType == source.componentType
        assert self.failedSaveRam.targetSystemId == source.systemId
        assert self.failedSaveRam.targetFolderPath == ""
        assert self.failedSaveRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedSaveRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedSaveRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedSaveRam.treat() == True
        assert self.failedSaveRam.processed == True
        assert self.failedSaveRam.untreat() == True
        assert self.failedSaveRam.processed == False

        assert self.failedSaveRam.lock() == True
        assert self.failedSaveRam.set_target_from_instance(source) == False
        assert self.failedSaveRam.update({"targetId": 1}) == False
        assert self.failedSaveRam.unlock() == True
        assert self.failedSaveRam.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedSaveRam
        except FailedSaveRam as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamStorageError):
            raise self.failedSaveRam
        with self.assertRaises(RamError):
            raise self.failedSaveRam
        with self.assertRaises(RamEvent):
            raise self.failedSaveRam
        with self.assertRaises(FailedSaveSystemStockage):
            raise self.failedSaveRam
        with self.assertRaises(SystemStockageStorageError):
            raise self.failedSaveRam
        with self.assertRaises(SystemStockageError):
            raise self.failedSaveRam
        with self.assertRaises(SystemStockageEvent):
            raise self.failedSaveRam
        with self.assertRaises(FailedSaveFolder):
            raise self.failedSaveRam
        with self.assertRaises(FolderStorageError):
            raise self.failedSaveRam
        with self.assertRaises(FolderError):
            raise self.failedSaveRam
        with self.assertRaises(FolderEvent):
            raise self.failedSaveRam
        with self.assertRaises(FailedSaveSystemComponent):
            raise self.failedSaveRam
        with self.assertRaises(SystemComponentStorageError):
            raise self.failedSaveRam
        with self.assertRaises(SystemComponentError):
            raise self.failedSaveRam
        with self.assertRaises(SystemComponentEvent):
            raise self.failedSaveRam
        with self.assertRaises(ClassStorageError):
            raise self.failedSaveRam
        with self.assertRaises(ClassStorageEvent):
            raise self.failedSaveRam
        with self.assertRaises(ClassError):
            raise self.failedSaveRam
        with self.assertRaises(ClassEvent):
            raise self.failedSaveRam
        with self.assertRaises(Error):
            raise self.failedSaveRam
        with self.assertRaises(Event):
            raise self.failedSaveRam
        with self.assertRaises(Exception):
            raise self.failedSaveRam

    def test_scenario_serialization_pipeline(self):
        received = self.failedSaveRam

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedSaveRam.__init_from_bytes__(received.to_bytes())
                received = FailedSaveRam.__init_from_json__(received.to_json())

        assert received == self.failedSaveRam
        assert received.checksum == self.failedSaveRam.checksum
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

        target = FailedSaveRam(readOnly=False)
        assert target.from_bytes(self.failedSaveRam.to_bytes()) == True
        assert target == self.failedSaveRam

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedSaveRam.to_dict()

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
            alteredFailedSaveRam = FailedSaveRam(readOnly=False)
            assert alteredFailedSaveRam.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedSaveRam.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedSaveRam.clone(readOnly=False)
        assert clone != self.failedSaveRam

        clone._uuid = self.failedSaveRam.uuid
        clone._instantiationDatetime = self.failedSaveRam.instantiationDatetime
        clone._lastModificationDatetime = self.failedSaveRam.lastModificationDatetime
        assert clone == self.failedSaveRam
        assert self.failedSaveRam.diff(clone) == {}

        clone.targetId = 88
        assert self.failedSaveRam.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedSaveRam(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedSaveRam.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedSaveRam.to_dict()) == True
        assert target.checksum == self.failedSaveRam.checksum
