"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedUpdateSystemStockage import *

class Test_failedUpdateSystemStockage_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemStockage

            attribute:
                failedUpdateSystemStockage: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateSystemStockage(self, readOnly: bool = False):
        return FailedUpdateSystemStockage(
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
            eventType="failedUpdateSystemStockage",
            event="failed update system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemStockage",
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
            self.failedUpdateSystemStockage = self.build_failedUpdateSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockage.set_target_from_instance(source) == True
        assert self.failedUpdateSystemStockage.targetId == 55
        assert self.failedUpdateSystemStockage.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockage.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockage.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockage.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockage.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockage.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockage.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedUpdateSystemStockage.treat() == True
        assert self.failedUpdateSystemStockage.processed == True
        assert self.failedUpdateSystemStockage.untreat() == True
        assert self.failedUpdateSystemStockage.processed == False

        assert self.failedUpdateSystemStockage.lock() == True
        assert self.failedUpdateSystemStockage.set_target_from_instance(source) == False
        assert self.failedUpdateSystemStockage.update({"targetId": 1}) == False
        assert self.failedUpdateSystemStockage.unlock() == True
        assert self.failedUpdateSystemStockage.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateSystemStockage
        except FailedUpdateSystemStockage as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageLifeCycleError):
            raise self.failedUpdateSystemStockage
        with self.assertRaises(SystemStockageError):
            raise self.failedUpdateSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise self.failedUpdateSystemStockage
        with self.assertRaises(FailedUpdateFolder):
            raise self.failedUpdateSystemStockage
        with self.assertRaises(FolderLifeCycleError):
            raise self.failedUpdateSystemStockage
        with self.assertRaises(FolderError):
            raise self.failedUpdateSystemStockage
        with self.assertRaises(FolderEvent):
            raise self.failedUpdateSystemStockage
        with self.assertRaises(FailedUpdateSystemComponent):
            raise self.failedUpdateSystemStockage
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedUpdateSystemStockage
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateSystemStockage
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedUpdateSystemStockage
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedUpdateSystemStockage
        with self.assertRaises(ClassError):
            raise self.failedUpdateSystemStockage
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateSystemStockage
        with self.assertRaises(Error):
            raise self.failedUpdateSystemStockage
        with self.assertRaises(Event):
            raise self.failedUpdateSystemStockage
        with self.assertRaises(Exception):
            raise self.failedUpdateSystemStockage

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateSystemStockage

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateSystemStockage.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateSystemStockage.__init_from_json__(received.to_json())

        assert received == self.failedUpdateSystemStockage
        assert received.checksum == self.failedUpdateSystemStockage.checksum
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

        target = FailedUpdateSystemStockage(readOnly=False)
        assert target.from_bytes(self.failedUpdateSystemStockage.to_bytes()) == True
        assert target == self.failedUpdateSystemStockage

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateSystemStockage.to_dict()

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
            alteredFailedUpdateSystemStockage = FailedUpdateSystemStockage(readOnly=False)
            assert alteredFailedUpdateSystemStockage.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateSystemStockage.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateSystemStockage.clone(readOnly=False)
        assert clone != self.failedUpdateSystemStockage

        clone._uuid = self.failedUpdateSystemStockage.uuid
        clone._instantiationDatetime = self.failedUpdateSystemStockage.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateSystemStockage.lastModificationDatetime
        assert clone == self.failedUpdateSystemStockage
        assert self.failedUpdateSystemStockage.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateSystemStockage.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateSystemStockage(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateSystemStockage.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateSystemStockage.to_dict()) == True
        assert target.checksum == self.failedUpdateSystemStockage.checksum
