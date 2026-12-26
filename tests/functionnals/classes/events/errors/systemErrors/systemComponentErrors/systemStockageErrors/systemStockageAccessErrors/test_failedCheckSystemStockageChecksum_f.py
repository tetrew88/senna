"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.failedCheckSystemStockageChecksum import *

class Test_failedCheckSystemStockageChecksum_f(unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemStockageChecksum

            attribute:
                failedCheckSystemStockageChecksum: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCheckSystemStockageChecksum(self, readOnly: bool = False):
        return FailedCheckSystemStockageChecksum(
            id=1,
            accessorName="test user",
            accessType="read",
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
            eventType="failedCheckSystemStockageChecksum",
            event="failed check system stockage checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemStockageChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemStockageChecksum",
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
            self.failedCheckSystemStockageChecksum = self.build_failedCheckSystemStockageChecksum()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCheckSystemStockageChecksum.set_target_from_instance(source) == True
        assert self.failedCheckSystemStockageChecksum.targetId == 55
        assert self.failedCheckSystemStockageChecksum.targetClassUuid == source.uuid
        assert self.failedCheckSystemStockageChecksum.targetComponentName == source.componentName
        assert self.failedCheckSystemStockageChecksum.targetComponentType == source.componentType
        assert self.failedCheckSystemStockageChecksum.targetSystemId == source.systemId
        assert self.failedCheckSystemStockageChecksum.targetFolderPath == source.folderPath
        assert self.failedCheckSystemStockageChecksum.targetFolderName == source.folderName
        assert self.failedCheckSystemStockageChecksum.targetFolderSize == source.folderSize
        assert self.failedCheckSystemStockageChecksum.targetFolderFileCount == source.folderFileCount
        assert self.failedCheckSystemStockageChecksum.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckSystemStockageChecksum.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckSystemStockageChecksum.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedCheckSystemStockageChecksum.treat() == True
        assert self.failedCheckSystemStockageChecksum.processed == True
        assert self.failedCheckSystemStockageChecksum.untreat() == True
        assert self.failedCheckSystemStockageChecksum.processed == False

        assert self.failedCheckSystemStockageChecksum.lock() == True
        assert self.failedCheckSystemStockageChecksum.set_target_from_instance(source) == False
        assert self.failedCheckSystemStockageChecksum.update({"targetId": 1}) == False
        assert self.failedCheckSystemStockageChecksum.unlock() == True
        assert self.failedCheckSystemStockageChecksum.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCheckSystemStockageChecksum
        except FailedCheckSystemStockageChecksum as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageAccessError):
            raise self.failedCheckSystemStockageChecksum
        with self.assertRaises(SystemStockageError):
            raise self.failedCheckSystemStockageChecksum
        with self.assertRaises(SystemStockageEvent):
            raise self.failedCheckSystemStockageChecksum
        with self.assertRaises(FailedCheckFolderChecksum):
            raise self.failedCheckSystemStockageChecksum
        with self.assertRaises(FolderAccessError):
            raise self.failedCheckSystemStockageChecksum
        with self.assertRaises(FolderError):
            raise self.failedCheckSystemStockageChecksum
        with self.assertRaises(FolderEvent):
            raise self.failedCheckSystemStockageChecksum
        with self.assertRaises(FailedCheckSystemComponentChecksum):
            raise self.failedCheckSystemStockageChecksum
        with self.assertRaises(SystemComponentAccessError):
            raise self.failedCheckSystemStockageChecksum
        with self.assertRaises(SystemComponentError):
            raise self.failedCheckSystemStockageChecksum
        with self.assertRaises(SystemComponentEvent):
            raise self.failedCheckSystemStockageChecksum
        with self.assertRaises(ClassAccessError):
            raise self.failedCheckSystemStockageChecksum
        with self.assertRaises(ClassAccessEvent):
            raise self.failedCheckSystemStockageChecksum
        with self.assertRaises(ClassError):
            raise self.failedCheckSystemStockageChecksum
        with self.assertRaises(ClassEvent):
            raise self.failedCheckSystemStockageChecksum
        with self.assertRaises(Error):
            raise self.failedCheckSystemStockageChecksum
        with self.assertRaises(Event):
            raise self.failedCheckSystemStockageChecksum
        with self.assertRaises(Exception):
            raise self.failedCheckSystemStockageChecksum

    def test_scenario_serialization_pipeline(self):
        received = self.failedCheckSystemStockageChecksum

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCheckSystemStockageChecksum.__init_from_bytes__(received.to_bytes())
                received = FailedCheckSystemStockageChecksum.__init_from_json__(received.to_json())

        assert received == self.failedCheckSystemStockageChecksum
        assert received.checksum == self.failedCheckSystemStockageChecksum.checksum
        assert received.accessorName == "test user"
        assert received.accessType == "read"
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

        target = FailedCheckSystemStockageChecksum(readOnly=False)
        assert target.from_bytes(self.failedCheckSystemStockageChecksum.to_bytes()) == True
        assert target == self.failedCheckSystemStockageChecksum

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCheckSystemStockageChecksum.to_dict()

        for key, alteredValue in [
            ("accessorName", "new user"),
            ("accessType", "write"),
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
            alteredFailedCheckSystemStockageChecksum = FailedCheckSystemStockageChecksum(readOnly=False)
            assert alteredFailedCheckSystemStockageChecksum.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCheckSystemStockageChecksum.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCheckSystemStockageChecksum.clone(readOnly=False)
        assert clone != self.failedCheckSystemStockageChecksum

        clone._uuid = self.failedCheckSystemStockageChecksum.uuid
        clone._instantiationDatetime = self.failedCheckSystemStockageChecksum.instantiationDatetime
        clone._lastModificationDatetime = self.failedCheckSystemStockageChecksum.lastModificationDatetime
        assert clone == self.failedCheckSystemStockageChecksum
        assert self.failedCheckSystemStockageChecksum.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCheckSystemStockageChecksum.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCheckSystemStockageChecksum(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCheckSystemStockageChecksum.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCheckSystemStockageChecksum.to_dict()) == True
        assert target.checksum == self.failedCheckSystemStockageChecksum.checksum
