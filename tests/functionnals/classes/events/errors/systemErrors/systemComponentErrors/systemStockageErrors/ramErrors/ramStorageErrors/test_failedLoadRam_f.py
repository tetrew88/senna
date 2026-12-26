"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.failedLoadRam import *

class Test_failedLoadRam_f(unittest.TestCase):
    """
        functional testing class of the FailedLoadRam

            attribute:
                failedLoadRam: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedLoadRam(self, readOnly: bool = False):
        return FailedLoadRam(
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
            eventType="failedLoadRam",
            event="failed load ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedLoadRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedLoadRam",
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
            self.failedLoadRam = self.build_failedLoadRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedLoadRam.set_target_from_instance(source) == True
        assert self.failedLoadRam.targetId == 55
        assert self.failedLoadRam.targetClassUuid == source.uuid
        assert self.failedLoadRam.targetComponentName == source.componentName
        assert self.failedLoadRam.targetComponentType == source.componentType
        assert self.failedLoadRam.targetSystemId == source.systemId
        assert self.failedLoadRam.targetFolderPath == ""
        assert self.failedLoadRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedLoadRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedLoadRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedLoadRam.treat() == True
        assert self.failedLoadRam.processed == True
        assert self.failedLoadRam.untreat() == True
        assert self.failedLoadRam.processed == False

        assert self.failedLoadRam.lock() == True
        assert self.failedLoadRam.set_target_from_instance(source) == False
        assert self.failedLoadRam.update({"targetId": 1}) == False
        assert self.failedLoadRam.unlock() == True
        assert self.failedLoadRam.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedLoadRam
        except FailedLoadRam as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamStorageError):
            raise self.failedLoadRam
        with self.assertRaises(RamError):
            raise self.failedLoadRam
        with self.assertRaises(RamEvent):
            raise self.failedLoadRam
        with self.assertRaises(FailedLoadSystemStockage):
            raise self.failedLoadRam
        with self.assertRaises(SystemStockageStorageError):
            raise self.failedLoadRam
        with self.assertRaises(SystemStockageError):
            raise self.failedLoadRam
        with self.assertRaises(SystemStockageEvent):
            raise self.failedLoadRam
        with self.assertRaises(FailedLoadFolder):
            raise self.failedLoadRam
        with self.assertRaises(FolderStorageError):
            raise self.failedLoadRam
        with self.assertRaises(FolderError):
            raise self.failedLoadRam
        with self.assertRaises(FolderEvent):
            raise self.failedLoadRam
        with self.assertRaises(FailedLoadSystemComponent):
            raise self.failedLoadRam
        with self.assertRaises(SystemComponentStorageError):
            raise self.failedLoadRam
        with self.assertRaises(SystemComponentError):
            raise self.failedLoadRam
        with self.assertRaises(SystemComponentEvent):
            raise self.failedLoadRam
        with self.assertRaises(ClassStorageError):
            raise self.failedLoadRam
        with self.assertRaises(ClassStorageEvent):
            raise self.failedLoadRam
        with self.assertRaises(ClassError):
            raise self.failedLoadRam
        with self.assertRaises(ClassEvent):
            raise self.failedLoadRam
        with self.assertRaises(Error):
            raise self.failedLoadRam
        with self.assertRaises(Event):
            raise self.failedLoadRam
        with self.assertRaises(Exception):
            raise self.failedLoadRam

    def test_scenario_serialization_pipeline(self):
        received = self.failedLoadRam

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedLoadRam.__init_from_bytes__(received.to_bytes())
                received = FailedLoadRam.__init_from_json__(received.to_json())

        assert received == self.failedLoadRam
        assert received.checksum == self.failedLoadRam.checksum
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

        target = FailedLoadRam(readOnly=False)
        assert target.from_bytes(self.failedLoadRam.to_bytes()) == True
        assert target == self.failedLoadRam

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedLoadRam.to_dict()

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
            alteredFailedLoadRam = FailedLoadRam(readOnly=False)
            assert alteredFailedLoadRam.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedLoadRam.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedLoadRam.clone(readOnly=False)
        assert clone != self.failedLoadRam

        clone._uuid = self.failedLoadRam.uuid
        clone._instantiationDatetime = self.failedLoadRam.instantiationDatetime
        clone._lastModificationDatetime = self.failedLoadRam.lastModificationDatetime
        assert clone == self.failedLoadRam
        assert self.failedLoadRam.diff(clone) == {}

        clone.targetId = 88
        assert self.failedLoadRam.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedLoadRam(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedLoadRam.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedLoadRam.to_dict()) == True
        assert target.checksum == self.failedLoadRam.checksum
