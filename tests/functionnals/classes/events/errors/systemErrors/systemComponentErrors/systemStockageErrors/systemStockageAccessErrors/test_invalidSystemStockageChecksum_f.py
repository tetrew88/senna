"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.invalidSystemStockageChecksum import *

class Test_invalidSystemStockageChecksum_f(unittest.TestCase):
    """
        functional testing class of the InvalidSystemStockageChecksum

            attribute:
                invalidSystemStockageChecksum: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_invalidSystemStockageChecksum(self, readOnly: bool = False):
        return InvalidSystemStockageChecksum(
            id=1,
            expectedChecksum="aaaaaaaa",
            actualChecksum="bbbbbbbb",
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
            eventType="invalidSystemStockageChecksum",
            event="invalid system stockage checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="InvalidSystemStockageChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="InvalidSystemStockageChecksum",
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
            self.invalidSystemStockageChecksum = self.build_invalidSystemStockageChecksum()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.invalidSystemStockageChecksum.set_target_from_instance(source) == True
        assert self.invalidSystemStockageChecksum.targetId == 55
        assert self.invalidSystemStockageChecksum.targetClassUuid == source.uuid
        assert self.invalidSystemStockageChecksum.targetComponentName == source.componentName
        assert self.invalidSystemStockageChecksum.targetComponentType == source.componentType
        assert self.invalidSystemStockageChecksum.targetSystemId == source.systemId
        assert self.invalidSystemStockageChecksum.targetFolderPath == source.folderPath
        assert self.invalidSystemStockageChecksum.targetFolderName == source.folderName
        assert self.invalidSystemStockageChecksum.targetFolderSize == source.folderSize
        assert self.invalidSystemStockageChecksum.targetFolderFileCount == source.folderFileCount
        assert self.invalidSystemStockageChecksum.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.invalidSystemStockageChecksum.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.invalidSystemStockageChecksum.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.invalidSystemStockageChecksum.treat() == True
        assert self.invalidSystemStockageChecksum.processed == True
        assert self.invalidSystemStockageChecksum.untreat() == True
        assert self.invalidSystemStockageChecksum.processed == False

        assert self.invalidSystemStockageChecksum.lock() == True
        assert self.invalidSystemStockageChecksum.set_target_from_instance(source) == False
        assert self.invalidSystemStockageChecksum.update({"targetId": 1}) == False
        assert self.invalidSystemStockageChecksum.unlock() == True
        assert self.invalidSystemStockageChecksum.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.invalidSystemStockageChecksum
        except InvalidSystemStockageChecksum as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageAccessError):
            raise self.invalidSystemStockageChecksum
        with self.assertRaises(SystemStockageError):
            raise self.invalidSystemStockageChecksum
        with self.assertRaises(SystemStockageEvent):
            raise self.invalidSystemStockageChecksum
        with self.assertRaises(InvalidFolderChecksum):
            raise self.invalidSystemStockageChecksum
        with self.assertRaises(FolderAccessError):
            raise self.invalidSystemStockageChecksum
        with self.assertRaises(FolderError):
            raise self.invalidSystemStockageChecksum
        with self.assertRaises(FolderEvent):
            raise self.invalidSystemStockageChecksum
        with self.assertRaises(InvalidSystemComponentChecksum):
            raise self.invalidSystemStockageChecksum
        with self.assertRaises(SystemComponentAccessError):
            raise self.invalidSystemStockageChecksum
        with self.assertRaises(SystemComponentError):
            raise self.invalidSystemStockageChecksum
        with self.assertRaises(SystemComponentEvent):
            raise self.invalidSystemStockageChecksum
        with self.assertRaises(ClassAccessError):
            raise self.invalidSystemStockageChecksum
        with self.assertRaises(ClassAccessEvent):
            raise self.invalidSystemStockageChecksum
        with self.assertRaises(ClassError):
            raise self.invalidSystemStockageChecksum
        with self.assertRaises(ClassEvent):
            raise self.invalidSystemStockageChecksum
        with self.assertRaises(Error):
            raise self.invalidSystemStockageChecksum
        with self.assertRaises(Event):
            raise self.invalidSystemStockageChecksum
        with self.assertRaises(Exception):
            raise self.invalidSystemStockageChecksum

    def test_scenario_serialization_pipeline(self):
        received = self.invalidSystemStockageChecksum

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = InvalidSystemStockageChecksum.__init_from_bytes__(received.to_bytes())
                received = InvalidSystemStockageChecksum.__init_from_json__(received.to_json())

        assert received == self.invalidSystemStockageChecksum
        assert received.checksum == self.invalidSystemStockageChecksum.checksum
        assert received.expectedChecksum == "aaaaaaaa"
        assert received.actualChecksum == "bbbbbbbb"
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

        target = InvalidSystemStockageChecksum(readOnly=False)
        assert target.from_bytes(self.invalidSystemStockageChecksum.to_bytes()) == True
        assert target == self.invalidSystemStockageChecksum

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.invalidSystemStockageChecksum.to_dict()

        for key, alteredValue in [
            ("expectedChecksum", "cccccccc"),
            ("actualChecksum", "dddddddd"),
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
            alteredInvalidSystemStockageChecksum = InvalidSystemStockageChecksum(readOnly=False)
            assert alteredInvalidSystemStockageChecksum.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredInvalidSystemStockageChecksum.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.invalidSystemStockageChecksum.clone(readOnly=False)
        assert clone != self.invalidSystemStockageChecksum

        clone._uuid = self.invalidSystemStockageChecksum.uuid
        clone._instantiationDatetime = self.invalidSystemStockageChecksum.instantiationDatetime
        clone._lastModificationDatetime = self.invalidSystemStockageChecksum.lastModificationDatetime
        assert clone == self.invalidSystemStockageChecksum
        assert self.invalidSystemStockageChecksum.diff(clone) == {}

        clone.targetId = 88
        assert self.invalidSystemStockageChecksum.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = InvalidSystemStockageChecksum(readOnly=False)
        checksum = target.checksum
        corrupted = self.invalidSystemStockageChecksum.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.invalidSystemStockageChecksum.to_dict()) == True
        assert target.checksum == self.invalidSystemStockageChecksum.checksum
