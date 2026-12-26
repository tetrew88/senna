"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.ramStorageError import *

class Test_ramStorageError_f(unittest.TestCase):
    """
        functional testing class of the RamStorageError

            attribute:
                ramStorageError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramStorageError(self, readOnly: bool = False):
        return RamStorageError(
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
            eventType="ramStorageError",
            event="ram storage error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamStorageError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamStorageError",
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
            self.ramStorageError = self.build_ramStorageError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramStorageError.set_target_from_instance(source) == True
        assert self.ramStorageError.targetId == 55
        assert self.ramStorageError.targetClassUuid == source.uuid
        assert self.ramStorageError.targetComponentName == source.componentName
        assert self.ramStorageError.targetComponentType == source.componentType
        assert self.ramStorageError.targetSystemId == source.systemId
        assert self.ramStorageError.targetFolderPath == ""
        assert self.ramStorageError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramStorageError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramStorageError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramStorageError.treat() == True
        assert self.ramStorageError.processed == True
        assert self.ramStorageError.untreat() == True
        assert self.ramStorageError.processed == False

        assert self.ramStorageError.lock() == True
        assert self.ramStorageError.set_target_from_instance(source) == False
        assert self.ramStorageError.update({"targetId": 1}) == False
        assert self.ramStorageError.unlock() == True
        assert self.ramStorageError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramStorageError
        except RamStorageError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamError):
            raise self.ramStorageError
        with self.assertRaises(RamEvent):
            raise self.ramStorageError
        with self.assertRaises(SystemStockageStorageError):
            raise self.ramStorageError
        with self.assertRaises(SystemStockageError):
            raise self.ramStorageError
        with self.assertRaises(SystemStockageEvent):
            raise self.ramStorageError
        with self.assertRaises(FolderStorageError):
            raise self.ramStorageError
        with self.assertRaises(FolderError):
            raise self.ramStorageError
        with self.assertRaises(FolderEvent):
            raise self.ramStorageError
        with self.assertRaises(SystemComponentStorageError):
            raise self.ramStorageError
        with self.assertRaises(SystemComponentError):
            raise self.ramStorageError
        with self.assertRaises(SystemComponentEvent):
            raise self.ramStorageError
        with self.assertRaises(ClassStorageError):
            raise self.ramStorageError
        with self.assertRaises(ClassStorageEvent):
            raise self.ramStorageError
        with self.assertRaises(ClassError):
            raise self.ramStorageError
        with self.assertRaises(ClassEvent):
            raise self.ramStorageError
        with self.assertRaises(Error):
            raise self.ramStorageError
        with self.assertRaises(Event):
            raise self.ramStorageError
        with self.assertRaises(Exception):
            raise self.ramStorageError

    def test_scenario_serialization_pipeline(self):
        received = self.ramStorageError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamStorageError.__init_from_bytes__(received.to_bytes())
                received = RamStorageError.__init_from_json__(received.to_json())

        assert received == self.ramStorageError
        assert received.checksum == self.ramStorageError.checksum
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

        target = RamStorageError(readOnly=False)
        assert target.from_bytes(self.ramStorageError.to_bytes()) == True
        assert target == self.ramStorageError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramStorageError.to_dict()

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
            alteredRamStorageError = RamStorageError(readOnly=False)
            assert alteredRamStorageError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamStorageError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramStorageError.clone(readOnly=False)
        assert clone != self.ramStorageError

        clone._uuid = self.ramStorageError.uuid
        clone._instantiationDatetime = self.ramStorageError.instantiationDatetime
        clone._lastModificationDatetime = self.ramStorageError.lastModificationDatetime
        assert clone == self.ramStorageError
        assert self.ramStorageError.diff(clone) == {}

        clone.targetId = 88
        assert self.ramStorageError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamStorageError(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramStorageError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramStorageError.to_dict()) == True
        assert target.checksum == self.ramStorageError.checksum
