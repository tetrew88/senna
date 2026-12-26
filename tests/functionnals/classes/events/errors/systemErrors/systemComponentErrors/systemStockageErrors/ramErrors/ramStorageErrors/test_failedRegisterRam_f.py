"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.failedRegisterRam import *

class Test_failedRegisterRam_f(unittest.TestCase):
    """
        functional testing class of the FailedRegisterRam

            attribute:
                failedRegisterRam: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedRegisterRam(self, readOnly: bool = False):
        return FailedRegisterRam(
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
            eventType="failedRegisterRam",
            event="failed register ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRegisterRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRegisterRam",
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
            self.failedRegisterRam = self.build_failedRegisterRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedRegisterRam.set_target_from_instance(source) == True
        assert self.failedRegisterRam.targetId == 55
        assert self.failedRegisterRam.targetClassUuid == source.uuid
        assert self.failedRegisterRam.targetComponentName == source.componentName
        assert self.failedRegisterRam.targetComponentType == source.componentType
        assert self.failedRegisterRam.targetSystemId == source.systemId
        assert self.failedRegisterRam.targetFolderPath == ""
        assert self.failedRegisterRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedRegisterRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedRegisterRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedRegisterRam.treat() == True
        assert self.failedRegisterRam.processed == True
        assert self.failedRegisterRam.untreat() == True
        assert self.failedRegisterRam.processed == False

        assert self.failedRegisterRam.lock() == True
        assert self.failedRegisterRam.set_target_from_instance(source) == False
        assert self.failedRegisterRam.update({"targetId": 1}) == False
        assert self.failedRegisterRam.unlock() == True
        assert self.failedRegisterRam.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedRegisterRam
        except FailedRegisterRam as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamStorageError):
            raise self.failedRegisterRam
        with self.assertRaises(RamError):
            raise self.failedRegisterRam
        with self.assertRaises(RamEvent):
            raise self.failedRegisterRam
        with self.assertRaises(FailedRegisterSystemStockage):
            raise self.failedRegisterRam
        with self.assertRaises(SystemStockageStorageError):
            raise self.failedRegisterRam
        with self.assertRaises(SystemStockageError):
            raise self.failedRegisterRam
        with self.assertRaises(SystemStockageEvent):
            raise self.failedRegisterRam
        with self.assertRaises(FailedRegisterFolder):
            raise self.failedRegisterRam
        with self.assertRaises(FolderStorageError):
            raise self.failedRegisterRam
        with self.assertRaises(FolderError):
            raise self.failedRegisterRam
        with self.assertRaises(FolderEvent):
            raise self.failedRegisterRam
        with self.assertRaises(FailedRegisterSystemComponent):
            raise self.failedRegisterRam
        with self.assertRaises(SystemComponentStorageError):
            raise self.failedRegisterRam
        with self.assertRaises(SystemComponentError):
            raise self.failedRegisterRam
        with self.assertRaises(SystemComponentEvent):
            raise self.failedRegisterRam
        with self.assertRaises(ClassStorageError):
            raise self.failedRegisterRam
        with self.assertRaises(ClassStorageEvent):
            raise self.failedRegisterRam
        with self.assertRaises(ClassError):
            raise self.failedRegisterRam
        with self.assertRaises(ClassEvent):
            raise self.failedRegisterRam
        with self.assertRaises(Error):
            raise self.failedRegisterRam
        with self.assertRaises(Event):
            raise self.failedRegisterRam
        with self.assertRaises(Exception):
            raise self.failedRegisterRam

    def test_scenario_serialization_pipeline(self):
        received = self.failedRegisterRam

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedRegisterRam.__init_from_bytes__(received.to_bytes())
                received = FailedRegisterRam.__init_from_json__(received.to_json())

        assert received == self.failedRegisterRam
        assert received.checksum == self.failedRegisterRam.checksum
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

        target = FailedRegisterRam(readOnly=False)
        assert target.from_bytes(self.failedRegisterRam.to_bytes()) == True
        assert target == self.failedRegisterRam

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedRegisterRam.to_dict()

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
            alteredFailedRegisterRam = FailedRegisterRam(readOnly=False)
            assert alteredFailedRegisterRam.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedRegisterRam.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedRegisterRam.clone(readOnly=False)
        assert clone != self.failedRegisterRam

        clone._uuid = self.failedRegisterRam.uuid
        clone._instantiationDatetime = self.failedRegisterRam.instantiationDatetime
        clone._lastModificationDatetime = self.failedRegisterRam.lastModificationDatetime
        assert clone == self.failedRegisterRam
        assert self.failedRegisterRam.diff(clone) == {}

        clone.targetId = 88
        assert self.failedRegisterRam.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedRegisterRam(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedRegisterRam.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedRegisterRam.to_dict()) == True
        assert target.checksum == self.failedRegisterRam.checksum
