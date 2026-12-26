"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.failedUnregisterRam import *

class Test_failedUnregisterRam_f(unittest.TestCase):
    """
        functional testing class of the FailedUnregisterRam

            attribute:
                failedUnregisterRam: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUnregisterRam(self, readOnly: bool = False):
        return FailedUnregisterRam(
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
            eventType="failedUnregisterRam",
            event="failed unregister ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnregisterRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnregisterRam",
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
            self.failedUnregisterRam = self.build_failedUnregisterRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUnregisterRam.set_target_from_instance(source) == True
        assert self.failedUnregisterRam.targetId == 55
        assert self.failedUnregisterRam.targetClassUuid == source.uuid
        assert self.failedUnregisterRam.targetComponentName == source.componentName
        assert self.failedUnregisterRam.targetComponentType == source.componentType
        assert self.failedUnregisterRam.targetSystemId == source.systemId
        assert self.failedUnregisterRam.targetFolderPath == ""
        assert self.failedUnregisterRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUnregisterRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUnregisterRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedUnregisterRam.treat() == True
        assert self.failedUnregisterRam.processed == True
        assert self.failedUnregisterRam.untreat() == True
        assert self.failedUnregisterRam.processed == False

        assert self.failedUnregisterRam.lock() == True
        assert self.failedUnregisterRam.set_target_from_instance(source) == False
        assert self.failedUnregisterRam.update({"targetId": 1}) == False
        assert self.failedUnregisterRam.unlock() == True
        assert self.failedUnregisterRam.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUnregisterRam
        except FailedUnregisterRam as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamStorageError):
            raise self.failedUnregisterRam
        with self.assertRaises(RamError):
            raise self.failedUnregisterRam
        with self.assertRaises(RamEvent):
            raise self.failedUnregisterRam
        with self.assertRaises(FailedUnregisterSystemStockage):
            raise self.failedUnregisterRam
        with self.assertRaises(SystemStockageStorageError):
            raise self.failedUnregisterRam
        with self.assertRaises(SystemStockageError):
            raise self.failedUnregisterRam
        with self.assertRaises(SystemStockageEvent):
            raise self.failedUnregisterRam
        with self.assertRaises(FailedUnregisterFolder):
            raise self.failedUnregisterRam
        with self.assertRaises(FolderStorageError):
            raise self.failedUnregisterRam
        with self.assertRaises(FolderError):
            raise self.failedUnregisterRam
        with self.assertRaises(FolderEvent):
            raise self.failedUnregisterRam
        with self.assertRaises(FailedUnregisterSystemComponent):
            raise self.failedUnregisterRam
        with self.assertRaises(SystemComponentStorageError):
            raise self.failedUnregisterRam
        with self.assertRaises(SystemComponentError):
            raise self.failedUnregisterRam
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUnregisterRam
        with self.assertRaises(ClassStorageError):
            raise self.failedUnregisterRam
        with self.assertRaises(ClassStorageEvent):
            raise self.failedUnregisterRam
        with self.assertRaises(ClassError):
            raise self.failedUnregisterRam
        with self.assertRaises(ClassEvent):
            raise self.failedUnregisterRam
        with self.assertRaises(Error):
            raise self.failedUnregisterRam
        with self.assertRaises(Event):
            raise self.failedUnregisterRam
        with self.assertRaises(Exception):
            raise self.failedUnregisterRam

    def test_scenario_serialization_pipeline(self):
        received = self.failedUnregisterRam

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUnregisterRam.__init_from_bytes__(received.to_bytes())
                received = FailedUnregisterRam.__init_from_json__(received.to_json())

        assert received == self.failedUnregisterRam
        assert received.checksum == self.failedUnregisterRam.checksum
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

        target = FailedUnregisterRam(readOnly=False)
        assert target.from_bytes(self.failedUnregisterRam.to_bytes()) == True
        assert target == self.failedUnregisterRam

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUnregisterRam.to_dict()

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
            alteredFailedUnregisterRam = FailedUnregisterRam(readOnly=False)
            assert alteredFailedUnregisterRam.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUnregisterRam.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUnregisterRam.clone(readOnly=False)
        assert clone != self.failedUnregisterRam

        clone._uuid = self.failedUnregisterRam.uuid
        clone._instantiationDatetime = self.failedUnregisterRam.instantiationDatetime
        clone._lastModificationDatetime = self.failedUnregisterRam.lastModificationDatetime
        assert clone == self.failedUnregisterRam
        assert self.failedUnregisterRam.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUnregisterRam.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUnregisterRam(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUnregisterRam.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUnregisterRam.to_dict()) == True
        assert target.checksum == self.failedUnregisterRam.checksum
