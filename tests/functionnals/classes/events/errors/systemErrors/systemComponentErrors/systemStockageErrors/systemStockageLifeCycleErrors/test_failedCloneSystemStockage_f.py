"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedCloneSystemStockage import *

class Test_failedCloneSystemStockage_f(unittest.TestCase):
    """
        functional testing class of the FailedCloneSystemStockage

            attribute:
                failedCloneSystemStockage: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCloneSystemStockage(self, readOnly: bool = False):
        return FailedCloneSystemStockage(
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
            eventType="failedCloneSystemStockage",
            event="failed clone system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCloneSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCloneSystemStockage",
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
            self.failedCloneSystemStockage = self.build_failedCloneSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCloneSystemStockage.set_target_from_instance(source) == True
        assert self.failedCloneSystemStockage.targetId == 55
        assert self.failedCloneSystemStockage.targetClassUuid == source.uuid
        assert self.failedCloneSystemStockage.targetComponentName == source.componentName
        assert self.failedCloneSystemStockage.targetComponentType == source.componentType
        assert self.failedCloneSystemStockage.targetSystemId == source.systemId
        assert self.failedCloneSystemStockage.targetFolderPath == source.folderPath
        assert self.failedCloneSystemStockage.targetFolderName == source.folderName
        assert self.failedCloneSystemStockage.targetFolderSize == source.folderSize
        assert self.failedCloneSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedCloneSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCloneSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCloneSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedCloneSystemStockage.treat() == True
        assert self.failedCloneSystemStockage.processed == True
        assert self.failedCloneSystemStockage.untreat() == True
        assert self.failedCloneSystemStockage.processed == False

        assert self.failedCloneSystemStockage.lock() == True
        assert self.failedCloneSystemStockage.set_target_from_instance(source) == False
        assert self.failedCloneSystemStockage.update({"targetId": 1}) == False
        assert self.failedCloneSystemStockage.unlock() == True
        assert self.failedCloneSystemStockage.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCloneSystemStockage
        except FailedCloneSystemStockage as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageLifeCycleError):
            raise self.failedCloneSystemStockage
        with self.assertRaises(SystemStockageError):
            raise self.failedCloneSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise self.failedCloneSystemStockage
        with self.assertRaises(FailedCloneFolder):
            raise self.failedCloneSystemStockage
        with self.assertRaises(FolderLifeCycleError):
            raise self.failedCloneSystemStockage
        with self.assertRaises(FolderError):
            raise self.failedCloneSystemStockage
        with self.assertRaises(FolderEvent):
            raise self.failedCloneSystemStockage
        with self.assertRaises(FailedCloneSystemComponent):
            raise self.failedCloneSystemStockage
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedCloneSystemStockage
        with self.assertRaises(SystemComponentError):
            raise self.failedCloneSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise self.failedCloneSystemStockage
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedCloneSystemStockage
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedCloneSystemStockage
        with self.assertRaises(ClassError):
            raise self.failedCloneSystemStockage
        with self.assertRaises(ClassEvent):
            raise self.failedCloneSystemStockage
        with self.assertRaises(Error):
            raise self.failedCloneSystemStockage
        with self.assertRaises(Event):
            raise self.failedCloneSystemStockage
        with self.assertRaises(Exception):
            raise self.failedCloneSystemStockage

    def test_scenario_serialization_pipeline(self):
        received = self.failedCloneSystemStockage

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCloneSystemStockage.__init_from_bytes__(received.to_bytes())
                received = FailedCloneSystemStockage.__init_from_json__(received.to_json())

        assert received == self.failedCloneSystemStockage
        assert received.checksum == self.failedCloneSystemStockage.checksum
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

        target = FailedCloneSystemStockage(readOnly=False)
        assert target.from_bytes(self.failedCloneSystemStockage.to_bytes()) == True
        assert target == self.failedCloneSystemStockage

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCloneSystemStockage.to_dict()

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
            alteredFailedCloneSystemStockage = FailedCloneSystemStockage(readOnly=False)
            assert alteredFailedCloneSystemStockage.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCloneSystemStockage.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCloneSystemStockage.clone(readOnly=False)
        assert clone != self.failedCloneSystemStockage

        clone._uuid = self.failedCloneSystemStockage.uuid
        clone._instantiationDatetime = self.failedCloneSystemStockage.instantiationDatetime
        clone._lastModificationDatetime = self.failedCloneSystemStockage.lastModificationDatetime
        assert clone == self.failedCloneSystemStockage
        assert self.failedCloneSystemStockage.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCloneSystemStockage.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCloneSystemStockage(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCloneSystemStockage.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCloneSystemStockage.to_dict()) == True
        assert target.checksum == self.failedCloneSystemStockage.checksum
