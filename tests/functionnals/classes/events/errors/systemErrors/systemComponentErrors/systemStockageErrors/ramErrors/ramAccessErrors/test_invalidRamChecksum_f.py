"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.invalidRamChecksum import *

class Test_invalidRamChecksum_f(unittest.TestCase):
    """
        functional testing class of the InvalidRamChecksum

            attribute:
                invalidRamChecksum: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_invalidRamChecksum(self, readOnly: bool = False):
        return InvalidRamChecksum(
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
            eventType="invalidRamChecksum",
            event="invalid ram checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="InvalidRamChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="InvalidRamChecksum",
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
            self.invalidRamChecksum = self.build_invalidRamChecksum()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.invalidRamChecksum.set_target_from_instance(source) == True
        assert self.invalidRamChecksum.targetId == 55
        assert self.invalidRamChecksum.targetClassUuid == source.uuid
        assert self.invalidRamChecksum.targetComponentName == source.componentName
        assert self.invalidRamChecksum.targetComponentType == source.componentType
        assert self.invalidRamChecksum.targetSystemId == source.systemId
        assert self.invalidRamChecksum.targetFolderPath == ""
        assert self.invalidRamChecksum.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.invalidRamChecksum.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.invalidRamChecksum.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.invalidRamChecksum.treat() == True
        assert self.invalidRamChecksum.processed == True
        assert self.invalidRamChecksum.untreat() == True
        assert self.invalidRamChecksum.processed == False

        assert self.invalidRamChecksum.lock() == True
        assert self.invalidRamChecksum.set_target_from_instance(source) == False
        assert self.invalidRamChecksum.update({"targetId": 1}) == False
        assert self.invalidRamChecksum.unlock() == True
        assert self.invalidRamChecksum.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.invalidRamChecksum
        except InvalidRamChecksum as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamAccessError):
            raise self.invalidRamChecksum
        with self.assertRaises(RamError):
            raise self.invalidRamChecksum
        with self.assertRaises(RamEvent):
            raise self.invalidRamChecksum
        with self.assertRaises(InvalidSystemStockageChecksum):
            raise self.invalidRamChecksum
        with self.assertRaises(SystemStockageAccessError):
            raise self.invalidRamChecksum
        with self.assertRaises(SystemStockageError):
            raise self.invalidRamChecksum
        with self.assertRaises(SystemStockageEvent):
            raise self.invalidRamChecksum
        with self.assertRaises(InvalidFolderChecksum):
            raise self.invalidRamChecksum
        with self.assertRaises(FolderAccessError):
            raise self.invalidRamChecksum
        with self.assertRaises(FolderError):
            raise self.invalidRamChecksum
        with self.assertRaises(FolderEvent):
            raise self.invalidRamChecksum
        with self.assertRaises(InvalidSystemComponentChecksum):
            raise self.invalidRamChecksum
        with self.assertRaises(SystemComponentAccessError):
            raise self.invalidRamChecksum
        with self.assertRaises(SystemComponentError):
            raise self.invalidRamChecksum
        with self.assertRaises(SystemComponentEvent):
            raise self.invalidRamChecksum
        with self.assertRaises(ClassAccessError):
            raise self.invalidRamChecksum
        with self.assertRaises(ClassAccessEvent):
            raise self.invalidRamChecksum
        with self.assertRaises(ClassError):
            raise self.invalidRamChecksum
        with self.assertRaises(ClassEvent):
            raise self.invalidRamChecksum
        with self.assertRaises(Error):
            raise self.invalidRamChecksum
        with self.assertRaises(Event):
            raise self.invalidRamChecksum
        with self.assertRaises(Exception):
            raise self.invalidRamChecksum

    def test_scenario_serialization_pipeline(self):
        received = self.invalidRamChecksum

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = InvalidRamChecksum.__init_from_bytes__(received.to_bytes())
                received = InvalidRamChecksum.__init_from_json__(received.to_json())

        assert received == self.invalidRamChecksum
        assert received.checksum == self.invalidRamChecksum.checksum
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

        target = InvalidRamChecksum(readOnly=False)
        assert target.from_bytes(self.invalidRamChecksum.to_bytes()) == True
        assert target == self.invalidRamChecksum

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.invalidRamChecksum.to_dict()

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
            alteredInvalidRamChecksum = InvalidRamChecksum(readOnly=False)
            assert alteredInvalidRamChecksum.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredInvalidRamChecksum.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.invalidRamChecksum.clone(readOnly=False)
        assert clone != self.invalidRamChecksum

        clone._uuid = self.invalidRamChecksum.uuid
        clone._instantiationDatetime = self.invalidRamChecksum.instantiationDatetime
        clone._lastModificationDatetime = self.invalidRamChecksum.lastModificationDatetime
        assert clone == self.invalidRamChecksum
        assert self.invalidRamChecksum.diff(clone) == {}

        clone.targetId = 88
        assert self.invalidRamChecksum.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = InvalidRamChecksum(readOnly=False)
        checksum = target.checksum
        corrupted = self.invalidRamChecksum.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.invalidRamChecksum.to_dict()) == True
        assert target.checksum == self.invalidRamChecksum.checksum
