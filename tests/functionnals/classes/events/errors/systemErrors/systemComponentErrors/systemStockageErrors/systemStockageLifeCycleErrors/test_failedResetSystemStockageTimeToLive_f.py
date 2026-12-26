"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedResetSystemStockageTimeToLive import *

class Test_failedResetSystemStockageTimeToLive_f(unittest.TestCase):
    """
        functional testing class of the FailedResetSystemStockageTimeToLive

            attribute:
                failedResetSystemStockageTimeToLive: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedResetSystemStockageTimeToLive(self, readOnly: bool = False):
        return FailedResetSystemStockageTimeToLive(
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
            eventType="failedResetSystemStockageTimeToLive",
            event="failed reset system stockage time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedResetSystemStockageTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedResetSystemStockageTimeToLive",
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
            self.failedResetSystemStockageTimeToLive = self.build_failedResetSystemStockageTimeToLive()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedResetSystemStockageTimeToLive.set_target_from_instance(source) == True
        assert self.failedResetSystemStockageTimeToLive.targetId == 55
        assert self.failedResetSystemStockageTimeToLive.targetClassUuid == source.uuid
        assert self.failedResetSystemStockageTimeToLive.targetComponentName == source.componentName
        assert self.failedResetSystemStockageTimeToLive.targetComponentType == source.componentType
        assert self.failedResetSystemStockageTimeToLive.targetSystemId == source.systemId
        assert self.failedResetSystemStockageTimeToLive.targetFolderPath == source.folderPath
        assert self.failedResetSystemStockageTimeToLive.targetFolderName == source.folderName
        assert self.failedResetSystemStockageTimeToLive.targetFolderSize == source.folderSize
        assert self.failedResetSystemStockageTimeToLive.targetFolderFileCount == source.folderFileCount
        assert self.failedResetSystemStockageTimeToLive.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedResetSystemStockageTimeToLive.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedResetSystemStockageTimeToLive.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedResetSystemStockageTimeToLive.treat() == True
        assert self.failedResetSystemStockageTimeToLive.processed == True
        assert self.failedResetSystemStockageTimeToLive.untreat() == True
        assert self.failedResetSystemStockageTimeToLive.processed == False

        assert self.failedResetSystemStockageTimeToLive.lock() == True
        assert self.failedResetSystemStockageTimeToLive.set_target_from_instance(source) == False
        assert self.failedResetSystemStockageTimeToLive.update({"targetId": 1}) == False
        assert self.failedResetSystemStockageTimeToLive.unlock() == True
        assert self.failedResetSystemStockageTimeToLive.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedResetSystemStockageTimeToLive
        except FailedResetSystemStockageTimeToLive as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageLifeCycleError):
            raise self.failedResetSystemStockageTimeToLive
        with self.assertRaises(SystemStockageError):
            raise self.failedResetSystemStockageTimeToLive
        with self.assertRaises(SystemStockageEvent):
            raise self.failedResetSystemStockageTimeToLive
        with self.assertRaises(FailedResetFolderTimeToLive):
            raise self.failedResetSystemStockageTimeToLive
        with self.assertRaises(FolderLifeCycleError):
            raise self.failedResetSystemStockageTimeToLive
        with self.assertRaises(FolderError):
            raise self.failedResetSystemStockageTimeToLive
        with self.assertRaises(FolderEvent):
            raise self.failedResetSystemStockageTimeToLive
        with self.assertRaises(FailedResetSystemComponentTimeToLive):
            raise self.failedResetSystemStockageTimeToLive
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedResetSystemStockageTimeToLive
        with self.assertRaises(SystemComponentError):
            raise self.failedResetSystemStockageTimeToLive
        with self.assertRaises(SystemComponentEvent):
            raise self.failedResetSystemStockageTimeToLive
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedResetSystemStockageTimeToLive
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedResetSystemStockageTimeToLive
        with self.assertRaises(ClassError):
            raise self.failedResetSystemStockageTimeToLive
        with self.assertRaises(ClassEvent):
            raise self.failedResetSystemStockageTimeToLive
        with self.assertRaises(Error):
            raise self.failedResetSystemStockageTimeToLive
        with self.assertRaises(Event):
            raise self.failedResetSystemStockageTimeToLive
        with self.assertRaises(Exception):
            raise self.failedResetSystemStockageTimeToLive

    def test_scenario_serialization_pipeline(self):
        received = self.failedResetSystemStockageTimeToLive

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedResetSystemStockageTimeToLive.__init_from_bytes__(received.to_bytes())
                received = FailedResetSystemStockageTimeToLive.__init_from_json__(received.to_json())

        assert received == self.failedResetSystemStockageTimeToLive
        assert received.checksum == self.failedResetSystemStockageTimeToLive.checksum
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

        target = FailedResetSystemStockageTimeToLive(readOnly=False)
        assert target.from_bytes(self.failedResetSystemStockageTimeToLive.to_bytes()) == True
        assert target == self.failedResetSystemStockageTimeToLive

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedResetSystemStockageTimeToLive.to_dict()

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
            alteredFailedResetSystemStockageTimeToLive = FailedResetSystemStockageTimeToLive(readOnly=False)
            assert alteredFailedResetSystemStockageTimeToLive.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedResetSystemStockageTimeToLive.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedResetSystemStockageTimeToLive.clone(readOnly=False)
        assert clone != self.failedResetSystemStockageTimeToLive

        clone._uuid = self.failedResetSystemStockageTimeToLive.uuid
        clone._instantiationDatetime = self.failedResetSystemStockageTimeToLive.instantiationDatetime
        clone._lastModificationDatetime = self.failedResetSystemStockageTimeToLive.lastModificationDatetime
        assert clone == self.failedResetSystemStockageTimeToLive
        assert self.failedResetSystemStockageTimeToLive.diff(clone) == {}

        clone.targetId = 88
        assert self.failedResetSystemStockageTimeToLive.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedResetSystemStockageTimeToLive(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedResetSystemStockageTimeToLive.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedResetSystemStockageTimeToLive.to_dict()) == True
        assert target.checksum == self.failedResetSystemStockageTimeToLive.checksum
