"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.failedCheckRamChecksum import *

class Test_failedCheckRamChecksum_f(unittest.TestCase):
    """
        functional testing class of the FailedCheckRamChecksum

            attribute:
                failedCheckRamChecksum: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCheckRamChecksum(self, readOnly: bool = False):
        return FailedCheckRamChecksum(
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
            eventType="failedCheckRamChecksum",
            event="failed check ram checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckRamChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckRamChecksum",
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
            self.failedCheckRamChecksum = self.build_failedCheckRamChecksum()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCheckRamChecksum.set_target_from_instance(source) == True
        assert self.failedCheckRamChecksum.targetId == 55
        assert self.failedCheckRamChecksum.targetClassUuid == source.uuid
        assert self.failedCheckRamChecksum.targetComponentName == source.componentName
        assert self.failedCheckRamChecksum.targetComponentType == source.componentType
        assert self.failedCheckRamChecksum.targetSystemId == source.systemId
        assert self.failedCheckRamChecksum.targetFolderPath == ""
        assert self.failedCheckRamChecksum.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckRamChecksum.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckRamChecksum.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedCheckRamChecksum.treat() == True
        assert self.failedCheckRamChecksum.processed == True
        assert self.failedCheckRamChecksum.untreat() == True
        assert self.failedCheckRamChecksum.processed == False

        assert self.failedCheckRamChecksum.lock() == True
        assert self.failedCheckRamChecksum.set_target_from_instance(source) == False
        assert self.failedCheckRamChecksum.update({"targetId": 1}) == False
        assert self.failedCheckRamChecksum.unlock() == True
        assert self.failedCheckRamChecksum.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCheckRamChecksum
        except FailedCheckRamChecksum as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamAccessError):
            raise self.failedCheckRamChecksum
        with self.assertRaises(RamError):
            raise self.failedCheckRamChecksum
        with self.assertRaises(RamEvent):
            raise self.failedCheckRamChecksum
        with self.assertRaises(FailedCheckSystemStockageChecksum):
            raise self.failedCheckRamChecksum
        with self.assertRaises(SystemStockageAccessError):
            raise self.failedCheckRamChecksum
        with self.assertRaises(SystemStockageError):
            raise self.failedCheckRamChecksum
        with self.assertRaises(SystemStockageEvent):
            raise self.failedCheckRamChecksum
        with self.assertRaises(FailedCheckFolderChecksum):
            raise self.failedCheckRamChecksum
        with self.assertRaises(FolderAccessError):
            raise self.failedCheckRamChecksum
        with self.assertRaises(FolderError):
            raise self.failedCheckRamChecksum
        with self.assertRaises(FolderEvent):
            raise self.failedCheckRamChecksum
        with self.assertRaises(FailedCheckSystemComponentChecksum):
            raise self.failedCheckRamChecksum
        with self.assertRaises(SystemComponentAccessError):
            raise self.failedCheckRamChecksum
        with self.assertRaises(SystemComponentError):
            raise self.failedCheckRamChecksum
        with self.assertRaises(SystemComponentEvent):
            raise self.failedCheckRamChecksum
        with self.assertRaises(ClassAccessError):
            raise self.failedCheckRamChecksum
        with self.assertRaises(ClassAccessEvent):
            raise self.failedCheckRamChecksum
        with self.assertRaises(ClassError):
            raise self.failedCheckRamChecksum
        with self.assertRaises(ClassEvent):
            raise self.failedCheckRamChecksum
        with self.assertRaises(Error):
            raise self.failedCheckRamChecksum
        with self.assertRaises(Event):
            raise self.failedCheckRamChecksum
        with self.assertRaises(Exception):
            raise self.failedCheckRamChecksum

    def test_scenario_serialization_pipeline(self):
        received = self.failedCheckRamChecksum

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCheckRamChecksum.__init_from_bytes__(received.to_bytes())
                received = FailedCheckRamChecksum.__init_from_json__(received.to_json())

        assert received == self.failedCheckRamChecksum
        assert received.checksum == self.failedCheckRamChecksum.checksum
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

        target = FailedCheckRamChecksum(readOnly=False)
        assert target.from_bytes(self.failedCheckRamChecksum.to_bytes()) == True
        assert target == self.failedCheckRamChecksum

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCheckRamChecksum.to_dict()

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
            alteredFailedCheckRamChecksum = FailedCheckRamChecksum(readOnly=False)
            assert alteredFailedCheckRamChecksum.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCheckRamChecksum.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCheckRamChecksum.clone(readOnly=False)
        assert clone != self.failedCheckRamChecksum

        clone._uuid = self.failedCheckRamChecksum.uuid
        clone._instantiationDatetime = self.failedCheckRamChecksum.instantiationDatetime
        clone._lastModificationDatetime = self.failedCheckRamChecksum.lastModificationDatetime
        assert clone == self.failedCheckRamChecksum
        assert self.failedCheckRamChecksum.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCheckRamChecksum.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCheckRamChecksum(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCheckRamChecksum.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCheckRamChecksum.to_dict()) == True
        assert target.checksum == self.failedCheckRamChecksum.checksum
