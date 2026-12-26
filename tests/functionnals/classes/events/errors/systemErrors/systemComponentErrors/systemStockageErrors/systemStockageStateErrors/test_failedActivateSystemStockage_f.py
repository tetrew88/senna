"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedActivateSystemStockage import *

class Test_failedActivateSystemStockage_f(unittest.TestCase):
    """
        functional testing class of the FailedActivateSystemStockage

            attribute:
                failedActivateSystemStockage: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedActivateSystemStockage(self, readOnly: bool = False):
        return FailedActivateSystemStockage(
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
            eventType="failedActivateSystemStockage",
            event="failed activate system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedActivateSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedActivateSystemStockage",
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
            self.failedActivateSystemStockage = self.build_failedActivateSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedActivateSystemStockage.set_target_from_instance(source) == True
        assert self.failedActivateSystemStockage.targetId == 55
        assert self.failedActivateSystemStockage.targetClassUuid == source.uuid
        assert self.failedActivateSystemStockage.targetComponentName == source.componentName
        assert self.failedActivateSystemStockage.targetComponentType == source.componentType
        assert self.failedActivateSystemStockage.targetSystemId == source.systemId
        assert self.failedActivateSystemStockage.targetFolderPath == source.folderPath
        assert self.failedActivateSystemStockage.targetFolderName == source.folderName
        assert self.failedActivateSystemStockage.targetFolderSize == source.folderSize
        assert self.failedActivateSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedActivateSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedActivateSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedActivateSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedActivateSystemStockage.treat() == True
        assert self.failedActivateSystemStockage.processed == True
        assert self.failedActivateSystemStockage.untreat() == True
        assert self.failedActivateSystemStockage.processed == False

        assert self.failedActivateSystemStockage.lock() == True
        assert self.failedActivateSystemStockage.set_target_from_instance(source) == False
        assert self.failedActivateSystemStockage.update({"targetId": 1}) == False
        assert self.failedActivateSystemStockage.unlock() == True
        assert self.failedActivateSystemStockage.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedActivateSystemStockage
        except FailedActivateSystemStockage as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageStateError):
            raise self.failedActivateSystemStockage
        with self.assertRaises(SystemStockageError):
            raise self.failedActivateSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise self.failedActivateSystemStockage
        with self.assertRaises(FailedActivateFolder):
            raise self.failedActivateSystemStockage
        with self.assertRaises(FolderStateError):
            raise self.failedActivateSystemStockage
        with self.assertRaises(FolderError):
            raise self.failedActivateSystemStockage
        with self.assertRaises(FolderEvent):
            raise self.failedActivateSystemStockage
        with self.assertRaises(FailedActivateSystemComponent):
            raise self.failedActivateSystemStockage
        with self.assertRaises(SystemComponentStateError):
            raise self.failedActivateSystemStockage
        with self.assertRaises(SystemComponentError):
            raise self.failedActivateSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise self.failedActivateSystemStockage
        with self.assertRaises(ClassStateError):
            raise self.failedActivateSystemStockage
        with self.assertRaises(ClassStateEvent):
            raise self.failedActivateSystemStockage
        with self.assertRaises(ClassError):
            raise self.failedActivateSystemStockage
        with self.assertRaises(ClassEvent):
            raise self.failedActivateSystemStockage
        with self.assertRaises(Error):
            raise self.failedActivateSystemStockage
        with self.assertRaises(Event):
            raise self.failedActivateSystemStockage
        with self.assertRaises(Exception):
            raise self.failedActivateSystemStockage

    def test_scenario_serialization_pipeline(self):
        received = self.failedActivateSystemStockage

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedActivateSystemStockage.__init_from_bytes__(received.to_bytes())
                received = FailedActivateSystemStockage.__init_from_json__(received.to_json())

        assert received == self.failedActivateSystemStockage
        assert received.checksum == self.failedActivateSystemStockage.checksum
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

        target = FailedActivateSystemStockage(readOnly=False)
        assert target.from_bytes(self.failedActivateSystemStockage.to_bytes()) == True
        assert target == self.failedActivateSystemStockage

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedActivateSystemStockage.to_dict()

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
            alteredFailedActivateSystemStockage = FailedActivateSystemStockage(readOnly=False)
            assert alteredFailedActivateSystemStockage.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedActivateSystemStockage.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedActivateSystemStockage.clone(readOnly=False)
        assert clone != self.failedActivateSystemStockage

        clone._uuid = self.failedActivateSystemStockage.uuid
        clone._instantiationDatetime = self.failedActivateSystemStockage.instantiationDatetime
        clone._lastModificationDatetime = self.failedActivateSystemStockage.lastModificationDatetime
        assert clone == self.failedActivateSystemStockage
        assert self.failedActivateSystemStockage.diff(clone) == {}

        clone.targetId = 88
        assert self.failedActivateSystemStockage.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedActivateSystemStockage(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedActivateSystemStockage.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedActivateSystemStockage.to_dict()) == True
        assert target.checksum == self.failedActivateSystemStockage.checksum
