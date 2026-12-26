"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedDisableSystemStockage import *

class Test_failedDisableSystemStockage_f(unittest.TestCase):
    """
        functional testing class of the FailedDisableSystemStockage

            attribute:
                failedDisableSystemStockage: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedDisableSystemStockage(self, readOnly: bool = False):
        return FailedDisableSystemStockage(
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
            eventType="failedDisableSystemStockage",
            event="failed disable system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedDisableSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedDisableSystemStockage",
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
            self.failedDisableSystemStockage = self.build_failedDisableSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedDisableSystemStockage.set_target_from_instance(source) == True
        assert self.failedDisableSystemStockage.targetId == 55
        assert self.failedDisableSystemStockage.targetClassUuid == source.uuid
        assert self.failedDisableSystemStockage.targetComponentName == source.componentName
        assert self.failedDisableSystemStockage.targetComponentType == source.componentType
        assert self.failedDisableSystemStockage.targetSystemId == source.systemId
        assert self.failedDisableSystemStockage.targetFolderPath == source.folderPath
        assert self.failedDisableSystemStockage.targetFolderName == source.folderName
        assert self.failedDisableSystemStockage.targetFolderSize == source.folderSize
        assert self.failedDisableSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedDisableSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedDisableSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedDisableSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedDisableSystemStockage.treat() == True
        assert self.failedDisableSystemStockage.processed == True
        assert self.failedDisableSystemStockage.untreat() == True
        assert self.failedDisableSystemStockage.processed == False

        assert self.failedDisableSystemStockage.lock() == True
        assert self.failedDisableSystemStockage.set_target_from_instance(source) == False
        assert self.failedDisableSystemStockage.update({"targetId": 1}) == False
        assert self.failedDisableSystemStockage.unlock() == True
        assert self.failedDisableSystemStockage.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedDisableSystemStockage
        except FailedDisableSystemStockage as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageStateError):
            raise self.failedDisableSystemStockage
        with self.assertRaises(SystemStockageError):
            raise self.failedDisableSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise self.failedDisableSystemStockage
        with self.assertRaises(FailedDisableFolder):
            raise self.failedDisableSystemStockage
        with self.assertRaises(FolderStateError):
            raise self.failedDisableSystemStockage
        with self.assertRaises(FolderError):
            raise self.failedDisableSystemStockage
        with self.assertRaises(FolderEvent):
            raise self.failedDisableSystemStockage
        with self.assertRaises(FailedDisableSystemComponent):
            raise self.failedDisableSystemStockage
        with self.assertRaises(SystemComponentStateError):
            raise self.failedDisableSystemStockage
        with self.assertRaises(SystemComponentError):
            raise self.failedDisableSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise self.failedDisableSystemStockage
        with self.assertRaises(ClassStateError):
            raise self.failedDisableSystemStockage
        with self.assertRaises(ClassStateEvent):
            raise self.failedDisableSystemStockage
        with self.assertRaises(ClassError):
            raise self.failedDisableSystemStockage
        with self.assertRaises(ClassEvent):
            raise self.failedDisableSystemStockage
        with self.assertRaises(Error):
            raise self.failedDisableSystemStockage
        with self.assertRaises(Event):
            raise self.failedDisableSystemStockage
        with self.assertRaises(Exception):
            raise self.failedDisableSystemStockage

    def test_scenario_serialization_pipeline(self):
        received = self.failedDisableSystemStockage

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedDisableSystemStockage.__init_from_bytes__(received.to_bytes())
                received = FailedDisableSystemStockage.__init_from_json__(received.to_json())

        assert received == self.failedDisableSystemStockage
        assert received.checksum == self.failedDisableSystemStockage.checksum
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

        target = FailedDisableSystemStockage(readOnly=False)
        assert target.from_bytes(self.failedDisableSystemStockage.to_bytes()) == True
        assert target == self.failedDisableSystemStockage

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedDisableSystemStockage.to_dict()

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
            alteredFailedDisableSystemStockage = FailedDisableSystemStockage(readOnly=False)
            assert alteredFailedDisableSystemStockage.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedDisableSystemStockage.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedDisableSystemStockage.clone(readOnly=False)
        assert clone != self.failedDisableSystemStockage

        clone._uuid = self.failedDisableSystemStockage.uuid
        clone._instantiationDatetime = self.failedDisableSystemStockage.instantiationDatetime
        clone._lastModificationDatetime = self.failedDisableSystemStockage.lastModificationDatetime
        assert clone == self.failedDisableSystemStockage
        assert self.failedDisableSystemStockage.diff(clone) == {}

        clone.targetId = 88
        assert self.failedDisableSystemStockage.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedDisableSystemStockage(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedDisableSystemStockage.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedDisableSystemStockage.to_dict()) == True
        assert target.checksum == self.failedDisableSystemStockage.checksum
