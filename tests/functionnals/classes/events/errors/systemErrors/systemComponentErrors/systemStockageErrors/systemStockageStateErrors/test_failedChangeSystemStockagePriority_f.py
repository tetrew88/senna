"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedChangeSystemStockagePriority import *

class Test_failedChangeSystemStockagePriority_f(unittest.TestCase):
    """
        functional testing class of the FailedChangeSystemStockagePriority

            attribute:
                failedChangeSystemStockagePriority: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedChangeSystemStockagePriority(self, readOnly: bool = False):
        return FailedChangeSystemStockagePriority(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="failedChangeSystemStockagePriority",
            event="failed change system stockage priority",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeSystemStockagePriority",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeSystemStockagePriority",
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
            self.failedChangeSystemStockagePriority = self.build_failedChangeSystemStockagePriority()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedChangeSystemStockagePriority.set_target_from_instance(source) == True
        assert self.failedChangeSystemStockagePriority.targetId == 55
        assert self.failedChangeSystemStockagePriority.targetClassUuid == source.uuid
        assert self.failedChangeSystemStockagePriority.targetComponentName == source.componentName
        assert self.failedChangeSystemStockagePriority.targetComponentType == source.componentType
        assert self.failedChangeSystemStockagePriority.targetSystemId == source.systemId
        assert self.failedChangeSystemStockagePriority.targetFolderPath == source.folderPath
        assert self.failedChangeSystemStockagePriority.targetFolderName == source.folderName
        assert self.failedChangeSystemStockagePriority.targetFolderSize == source.folderSize
        assert self.failedChangeSystemStockagePriority.targetFolderFileCount == source.folderFileCount
        assert self.failedChangeSystemStockagePriority.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedChangeSystemStockagePriority.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedChangeSystemStockagePriority.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedChangeSystemStockagePriority.treat() == True
        assert self.failedChangeSystemStockagePriority.processed == True
        assert self.failedChangeSystemStockagePriority.untreat() == True
        assert self.failedChangeSystemStockagePriority.processed == False

        assert self.failedChangeSystemStockagePriority.lock() == True
        assert self.failedChangeSystemStockagePriority.set_target_from_instance(source) == False
        assert self.failedChangeSystemStockagePriority.update({"targetId": 1}) == False
        assert self.failedChangeSystemStockagePriority.unlock() == True
        assert self.failedChangeSystemStockagePriority.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedChangeSystemStockagePriority
        except FailedChangeSystemStockagePriority as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageStateError):
            raise self.failedChangeSystemStockagePriority
        with self.assertRaises(SystemStockageError):
            raise self.failedChangeSystemStockagePriority
        with self.assertRaises(SystemStockageEvent):
            raise self.failedChangeSystemStockagePriority
        with self.assertRaises(FailedChangeFolderPriority):
            raise self.failedChangeSystemStockagePriority
        with self.assertRaises(FolderStateError):
            raise self.failedChangeSystemStockagePriority
        with self.assertRaises(FolderError):
            raise self.failedChangeSystemStockagePriority
        with self.assertRaises(FolderEvent):
            raise self.failedChangeSystemStockagePriority
        with self.assertRaises(FailedChangeSystemComponentPriority):
            raise self.failedChangeSystemStockagePriority
        with self.assertRaises(SystemComponentStateError):
            raise self.failedChangeSystemStockagePriority
        with self.assertRaises(SystemComponentError):
            raise self.failedChangeSystemStockagePriority
        with self.assertRaises(SystemComponentEvent):
            raise self.failedChangeSystemStockagePriority
        with self.assertRaises(ClassStateError):
            raise self.failedChangeSystemStockagePriority
        with self.assertRaises(ClassStateEvent):
            raise self.failedChangeSystemStockagePriority
        with self.assertRaises(ClassError):
            raise self.failedChangeSystemStockagePriority
        with self.assertRaises(ClassEvent):
            raise self.failedChangeSystemStockagePriority
        with self.assertRaises(Error):
            raise self.failedChangeSystemStockagePriority
        with self.assertRaises(Event):
            raise self.failedChangeSystemStockagePriority
        with self.assertRaises(Exception):
            raise self.failedChangeSystemStockagePriority

    def test_scenario_serialization_pipeline(self):
        received = self.failedChangeSystemStockagePriority

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedChangeSystemStockagePriority.__init_from_bytes__(received.to_bytes())
                received = FailedChangeSystemStockagePriority.__init_from_json__(received.to_json())

        assert received == self.failedChangeSystemStockagePriority
        assert received.checksum == self.failedChangeSystemStockagePriority.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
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

        target = FailedChangeSystemStockagePriority(readOnly=False)
        assert target.from_bytes(self.failedChangeSystemStockagePriority.to_bytes()) == True
        assert target == self.failedChangeSystemStockagePriority

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedChangeSystemStockagePriority.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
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
            alteredFailedChangeSystemStockagePriority = FailedChangeSystemStockagePriority(readOnly=False)
            assert alteredFailedChangeSystemStockagePriority.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedChangeSystemStockagePriority.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedChangeSystemStockagePriority.clone(readOnly=False)
        assert clone != self.failedChangeSystemStockagePriority

        clone._uuid = self.failedChangeSystemStockagePriority.uuid
        clone._instantiationDatetime = self.failedChangeSystemStockagePriority.instantiationDatetime
        clone._lastModificationDatetime = self.failedChangeSystemStockagePriority.lastModificationDatetime
        assert clone == self.failedChangeSystemStockagePriority
        assert self.failedChangeSystemStockagePriority.diff(clone) == {}

        clone.targetId = 88
        assert self.failedChangeSystemStockagePriority.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedChangeSystemStockagePriority(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedChangeSystemStockagePriority.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedChangeSystemStockagePriority.to_dict()) == True
        assert target.checksum == self.failedChangeSystemStockagePriority.checksum
