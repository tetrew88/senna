"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedCheckSystemStockageConformity import *

class Test_failedCheckSystemStockageConformity_f(unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemStockageConformity

            attribute:
                failedCheckSystemStockageConformity: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCheckSystemStockageConformity(self, readOnly: bool = False):
        return FailedCheckSystemStockageConformity(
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
            eventType="failedCheckSystemStockageConformity",
            event="failed check system stockage conformity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemStockageConformity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemStockageConformity",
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
            self.failedCheckSystemStockageConformity = self.build_failedCheckSystemStockageConformity()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCheckSystemStockageConformity.set_target_from_instance(source) == True
        assert self.failedCheckSystemStockageConformity.targetId == 55
        assert self.failedCheckSystemStockageConformity.targetClassUuid == source.uuid
        assert self.failedCheckSystemStockageConformity.targetComponentName == source.componentName
        assert self.failedCheckSystemStockageConformity.targetComponentType == source.componentType
        assert self.failedCheckSystemStockageConformity.targetSystemId == source.systemId
        assert self.failedCheckSystemStockageConformity.targetFolderPath == source.folderPath
        assert self.failedCheckSystemStockageConformity.targetFolderName == source.folderName
        assert self.failedCheckSystemStockageConformity.targetFolderSize == source.folderSize
        assert self.failedCheckSystemStockageConformity.targetFolderFileCount == source.folderFileCount
        assert self.failedCheckSystemStockageConformity.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckSystemStockageConformity.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckSystemStockageConformity.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedCheckSystemStockageConformity.treat() == True
        assert self.failedCheckSystemStockageConformity.processed == True
        assert self.failedCheckSystemStockageConformity.untreat() == True
        assert self.failedCheckSystemStockageConformity.processed == False

        assert self.failedCheckSystemStockageConformity.lock() == True
        assert self.failedCheckSystemStockageConformity.set_target_from_instance(source) == False
        assert self.failedCheckSystemStockageConformity.update({"targetId": 1}) == False
        assert self.failedCheckSystemStockageConformity.unlock() == True
        assert self.failedCheckSystemStockageConformity.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCheckSystemStockageConformity
        except FailedCheckSystemStockageConformity as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageStateError):
            raise self.failedCheckSystemStockageConformity
        with self.assertRaises(SystemStockageError):
            raise self.failedCheckSystemStockageConformity
        with self.assertRaises(SystemStockageEvent):
            raise self.failedCheckSystemStockageConformity
        with self.assertRaises(FailedCheckFolderConformity):
            raise self.failedCheckSystemStockageConformity
        with self.assertRaises(FolderStateError):
            raise self.failedCheckSystemStockageConformity
        with self.assertRaises(FolderError):
            raise self.failedCheckSystemStockageConformity
        with self.assertRaises(FolderEvent):
            raise self.failedCheckSystemStockageConformity
        with self.assertRaises(FailedCheckSystemComponentConformity):
            raise self.failedCheckSystemStockageConformity
        with self.assertRaises(SystemComponentStateError):
            raise self.failedCheckSystemStockageConformity
        with self.assertRaises(SystemComponentError):
            raise self.failedCheckSystemStockageConformity
        with self.assertRaises(SystemComponentEvent):
            raise self.failedCheckSystemStockageConformity
        with self.assertRaises(ClassStateError):
            raise self.failedCheckSystemStockageConformity
        with self.assertRaises(ClassStateEvent):
            raise self.failedCheckSystemStockageConformity
        with self.assertRaises(ClassError):
            raise self.failedCheckSystemStockageConformity
        with self.assertRaises(ClassEvent):
            raise self.failedCheckSystemStockageConformity
        with self.assertRaises(Error):
            raise self.failedCheckSystemStockageConformity
        with self.assertRaises(Event):
            raise self.failedCheckSystemStockageConformity
        with self.assertRaises(Exception):
            raise self.failedCheckSystemStockageConformity

    def test_scenario_serialization_pipeline(self):
        received = self.failedCheckSystemStockageConformity

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCheckSystemStockageConformity.__init_from_bytes__(received.to_bytes())
                received = FailedCheckSystemStockageConformity.__init_from_json__(received.to_json())

        assert received == self.failedCheckSystemStockageConformity
        assert received.checksum == self.failedCheckSystemStockageConformity.checksum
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

        target = FailedCheckSystemStockageConformity(readOnly=False)
        assert target.from_bytes(self.failedCheckSystemStockageConformity.to_bytes()) == True
        assert target == self.failedCheckSystemStockageConformity

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCheckSystemStockageConformity.to_dict()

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
            alteredFailedCheckSystemStockageConformity = FailedCheckSystemStockageConformity(readOnly=False)
            assert alteredFailedCheckSystemStockageConformity.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCheckSystemStockageConformity.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCheckSystemStockageConformity.clone(readOnly=False)
        assert clone != self.failedCheckSystemStockageConformity

        clone._uuid = self.failedCheckSystemStockageConformity.uuid
        clone._instantiationDatetime = self.failedCheckSystemStockageConformity.instantiationDatetime
        clone._lastModificationDatetime = self.failedCheckSystemStockageConformity.lastModificationDatetime
        assert clone == self.failedCheckSystemStockageConformity
        assert self.failedCheckSystemStockageConformity.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCheckSystemStockageConformity.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCheckSystemStockageConformity(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCheckSystemStockageConformity.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCheckSystemStockageConformity.to_dict()) == True
        assert target.checksum == self.failedCheckSystemStockageConformity.checksum
