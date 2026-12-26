"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.systemStockageExpiredError import *

class Test_systemStockageExpiredError_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageExpiredError

            attribute:
                systemStockageExpiredError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageExpiredError(self, readOnly: bool = False):
        return SystemStockageExpiredError(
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
            eventType="systemStockageExpiredError",
            event="system stockage expired error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageExpiredError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageExpiredError",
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
            self.systemStockageExpiredError = self.build_systemStockageExpiredError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageExpiredError.set_target_from_instance(source) == True
        assert self.systemStockageExpiredError.targetId == 55
        assert self.systemStockageExpiredError.targetClassUuid == source.uuid
        assert self.systemStockageExpiredError.targetComponentName == source.componentName
        assert self.systemStockageExpiredError.targetComponentType == source.componentType
        assert self.systemStockageExpiredError.targetSystemId == source.systemId
        assert self.systemStockageExpiredError.targetFolderPath == source.folderPath
        assert self.systemStockageExpiredError.targetFolderName == source.folderName
        assert self.systemStockageExpiredError.targetFolderSize == source.folderSize
        assert self.systemStockageExpiredError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageExpiredError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageExpiredError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageExpiredError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageExpiredError.treat() == True
        assert self.systemStockageExpiredError.processed == True
        assert self.systemStockageExpiredError.untreat() == True
        assert self.systemStockageExpiredError.processed == False

        assert self.systemStockageExpiredError.lock() == True
        assert self.systemStockageExpiredError.set_target_from_instance(source) == False
        assert self.systemStockageExpiredError.update({"targetId": 1}) == False
        assert self.systemStockageExpiredError.unlock() == True
        assert self.systemStockageExpiredError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageExpiredError
        except SystemStockageExpiredError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageLifeCycleError):
            raise self.systemStockageExpiredError
        with self.assertRaises(SystemStockageError):
            raise self.systemStockageExpiredError
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageExpiredError
        with self.assertRaises(FolderExpiredError):
            raise self.systemStockageExpiredError
        with self.assertRaises(FolderLifeCycleError):
            raise self.systemStockageExpiredError
        with self.assertRaises(FolderError):
            raise self.systemStockageExpiredError
        with self.assertRaises(FolderEvent):
            raise self.systemStockageExpiredError
        with self.assertRaises(SystemComponentExpiredError):
            raise self.systemStockageExpiredError
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.systemStockageExpiredError
        with self.assertRaises(SystemComponentError):
            raise self.systemStockageExpiredError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageExpiredError
        with self.assertRaises(ClassLifeCycleError):
            raise self.systemStockageExpiredError
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemStockageExpiredError
        with self.assertRaises(ClassError):
            raise self.systemStockageExpiredError
        with self.assertRaises(ClassEvent):
            raise self.systemStockageExpiredError
        with self.assertRaises(Error):
            raise self.systemStockageExpiredError
        with self.assertRaises(Event):
            raise self.systemStockageExpiredError
        with self.assertRaises(Exception):
            raise self.systemStockageExpiredError

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageExpiredError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageExpiredError.__init_from_bytes__(received.to_bytes())
                received = SystemStockageExpiredError.__init_from_json__(received.to_json())

        assert received == self.systemStockageExpiredError
        assert received.checksum == self.systemStockageExpiredError.checksum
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

        target = SystemStockageExpiredError(readOnly=False)
        assert target.from_bytes(self.systemStockageExpiredError.to_bytes()) == True
        assert target == self.systemStockageExpiredError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageExpiredError.to_dict()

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
            alteredSystemStockageExpiredError = SystemStockageExpiredError(readOnly=False)
            assert alteredSystemStockageExpiredError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageExpiredError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageExpiredError.clone(readOnly=False)
        assert clone != self.systemStockageExpiredError

        clone._uuid = self.systemStockageExpiredError.uuid
        clone._instantiationDatetime = self.systemStockageExpiredError.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageExpiredError.lastModificationDatetime
        assert clone == self.systemStockageExpiredError
        assert self.systemStockageExpiredError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageExpiredError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageExpiredError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageExpiredError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageExpiredError.to_dict()) == True
        assert target.checksum == self.systemStockageExpiredError.checksum
