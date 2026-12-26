"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.systemStockageLifeCycleError import *

class Test_systemStockageLifeCycleError_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageLifeCycleError

            attribute:
                systemStockageLifeCycleError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageLifeCycleError(self, readOnly: bool = False):
        return SystemStockageLifeCycleError(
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
            eventType="systemStockageLifeCycleError",
            event="system stockage life cycle error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageLifeCycleError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageLifeCycleError",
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
            self.systemStockageLifeCycleError = self.build_systemStockageLifeCycleError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageLifeCycleError.set_target_from_instance(source) == True
        assert self.systemStockageLifeCycleError.targetId == 55
        assert self.systemStockageLifeCycleError.targetClassUuid == source.uuid
        assert self.systemStockageLifeCycleError.targetComponentName == source.componentName
        assert self.systemStockageLifeCycleError.targetComponentType == source.componentType
        assert self.systemStockageLifeCycleError.targetSystemId == source.systemId
        assert self.systemStockageLifeCycleError.targetFolderPath == source.folderPath
        assert self.systemStockageLifeCycleError.targetFolderName == source.folderName
        assert self.systemStockageLifeCycleError.targetFolderSize == source.folderSize
        assert self.systemStockageLifeCycleError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageLifeCycleError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageLifeCycleError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageLifeCycleError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageLifeCycleError.treat() == True
        assert self.systemStockageLifeCycleError.processed == True
        assert self.systemStockageLifeCycleError.untreat() == True
        assert self.systemStockageLifeCycleError.processed == False

        assert self.systemStockageLifeCycleError.lock() == True
        assert self.systemStockageLifeCycleError.set_target_from_instance(source) == False
        assert self.systemStockageLifeCycleError.update({"targetId": 1}) == False
        assert self.systemStockageLifeCycleError.unlock() == True
        assert self.systemStockageLifeCycleError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageLifeCycleError
        except SystemStockageLifeCycleError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageError):
            raise self.systemStockageLifeCycleError
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageLifeCycleError
        with self.assertRaises(FolderLifeCycleError):
            raise self.systemStockageLifeCycleError
        with self.assertRaises(FolderError):
            raise self.systemStockageLifeCycleError
        with self.assertRaises(FolderEvent):
            raise self.systemStockageLifeCycleError
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.systemStockageLifeCycleError
        with self.assertRaises(SystemComponentError):
            raise self.systemStockageLifeCycleError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageLifeCycleError
        with self.assertRaises(ClassLifeCycleError):
            raise self.systemStockageLifeCycleError
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemStockageLifeCycleError
        with self.assertRaises(ClassError):
            raise self.systemStockageLifeCycleError
        with self.assertRaises(ClassEvent):
            raise self.systemStockageLifeCycleError
        with self.assertRaises(Error):
            raise self.systemStockageLifeCycleError
        with self.assertRaises(Event):
            raise self.systemStockageLifeCycleError
        with self.assertRaises(Exception):
            raise self.systemStockageLifeCycleError

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageLifeCycleError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageLifeCycleError.__init_from_bytes__(received.to_bytes())
                received = SystemStockageLifeCycleError.__init_from_json__(received.to_json())

        assert received == self.systemStockageLifeCycleError
        assert received.checksum == self.systemStockageLifeCycleError.checksum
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

        target = SystemStockageLifeCycleError(readOnly=False)
        assert target.from_bytes(self.systemStockageLifeCycleError.to_bytes()) == True
        assert target == self.systemStockageLifeCycleError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageLifeCycleError.to_dict()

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
            alteredSystemStockageLifeCycleError = SystemStockageLifeCycleError(readOnly=False)
            assert alteredSystemStockageLifeCycleError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageLifeCycleError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageLifeCycleError.clone(readOnly=False)
        assert clone != self.systemStockageLifeCycleError

        clone._uuid = self.systemStockageLifeCycleError.uuid
        clone._instantiationDatetime = self.systemStockageLifeCycleError.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageLifeCycleError.lastModificationDatetime
        assert clone == self.systemStockageLifeCycleError
        assert self.systemStockageLifeCycleError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageLifeCycleError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageLifeCycleError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageLifeCycleError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageLifeCycleError.to_dict()) == True
        assert target.checksum == self.systemStockageLifeCycleError.checksum
