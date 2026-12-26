"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedUpdateSystemStockageTimeToLive import *

class Test_failedUpdateSystemStockageTimeToLive_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemStockageTimeToLive

            attribute:
                failedUpdateSystemStockageTimeToLive: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateSystemStockageTimeToLive(self, readOnly: bool = False):
        return FailedUpdateSystemStockageTimeToLive(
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
            eventType="failedUpdateSystemStockageTimeToLive",
            event="failed update system stockage time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemStockageTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemStockageTimeToLive",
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
            self.failedUpdateSystemStockageTimeToLive = self.build_failedUpdateSystemStockageTimeToLive()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageTimeToLive.set_target_from_instance(source) == True
        assert self.failedUpdateSystemStockageTimeToLive.targetId == 55
        assert self.failedUpdateSystemStockageTimeToLive.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageTimeToLive.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageTimeToLive.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageTimeToLive.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageTimeToLive.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageTimeToLive.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageTimeToLive.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedUpdateSystemStockageTimeToLive.treat() == True
        assert self.failedUpdateSystemStockageTimeToLive.processed == True
        assert self.failedUpdateSystemStockageTimeToLive.untreat() == True
        assert self.failedUpdateSystemStockageTimeToLive.processed == False

        assert self.failedUpdateSystemStockageTimeToLive.lock() == True
        assert self.failedUpdateSystemStockageTimeToLive.set_target_from_instance(source) == False
        assert self.failedUpdateSystemStockageTimeToLive.update({"targetId": 1}) == False
        assert self.failedUpdateSystemStockageTimeToLive.unlock() == True
        assert self.failedUpdateSystemStockageTimeToLive.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateSystemStockageTimeToLive
        except FailedUpdateSystemStockageTimeToLive as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageLifeCycleError):
            raise self.failedUpdateSystemStockageTimeToLive
        with self.assertRaises(SystemStockageError):
            raise self.failedUpdateSystemStockageTimeToLive
        with self.assertRaises(SystemStockageEvent):
            raise self.failedUpdateSystemStockageTimeToLive
        with self.assertRaises(FailedUpdateFolderTimeToLive):
            raise self.failedUpdateSystemStockageTimeToLive
        with self.assertRaises(FolderLifeCycleError):
            raise self.failedUpdateSystemStockageTimeToLive
        with self.assertRaises(FolderError):
            raise self.failedUpdateSystemStockageTimeToLive
        with self.assertRaises(FolderEvent):
            raise self.failedUpdateSystemStockageTimeToLive
        with self.assertRaises(FailedUpdateSystemComponentTimeToLive):
            raise self.failedUpdateSystemStockageTimeToLive
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedUpdateSystemStockageTimeToLive
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateSystemStockageTimeToLive
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateSystemStockageTimeToLive
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedUpdateSystemStockageTimeToLive
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedUpdateSystemStockageTimeToLive
        with self.assertRaises(ClassError):
            raise self.failedUpdateSystemStockageTimeToLive
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateSystemStockageTimeToLive
        with self.assertRaises(Error):
            raise self.failedUpdateSystemStockageTimeToLive
        with self.assertRaises(Event):
            raise self.failedUpdateSystemStockageTimeToLive
        with self.assertRaises(Exception):
            raise self.failedUpdateSystemStockageTimeToLive

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateSystemStockageTimeToLive

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateSystemStockageTimeToLive.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateSystemStockageTimeToLive.__init_from_json__(received.to_json())

        assert received == self.failedUpdateSystemStockageTimeToLive
        assert received.checksum == self.failedUpdateSystemStockageTimeToLive.checksum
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

        target = FailedUpdateSystemStockageTimeToLive(readOnly=False)
        assert target.from_bytes(self.failedUpdateSystemStockageTimeToLive.to_bytes()) == True
        assert target == self.failedUpdateSystemStockageTimeToLive

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateSystemStockageTimeToLive.to_dict()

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
            alteredFailedUpdateSystemStockageTimeToLive = FailedUpdateSystemStockageTimeToLive(readOnly=False)
            assert alteredFailedUpdateSystemStockageTimeToLive.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateSystemStockageTimeToLive.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateSystemStockageTimeToLive.clone(readOnly=False)
        assert clone != self.failedUpdateSystemStockageTimeToLive

        clone._uuid = self.failedUpdateSystemStockageTimeToLive.uuid
        clone._instantiationDatetime = self.failedUpdateSystemStockageTimeToLive.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateSystemStockageTimeToLive.lastModificationDatetime
        assert clone == self.failedUpdateSystemStockageTimeToLive
        assert self.failedUpdateSystemStockageTimeToLive.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateSystemStockageTimeToLive.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateSystemStockageTimeToLive(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateSystemStockageTimeToLive.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateSystemStockageTimeToLive.to_dict()) == True
        assert target.checksum == self.failedUpdateSystemStockageTimeToLive.checksum
