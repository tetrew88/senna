"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.systemStockageNotFound import *

class Test_systemStockageNotFound_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageNotFound

            attribute:
                systemStockageNotFound: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageNotFound(self, readOnly: bool = False):
        return SystemStockageNotFound(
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
            eventType="systemStockageNotFound",
            event="system stockage not found",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageNotFound",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageNotFound",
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
            self.systemStockageNotFound = self.build_systemStockageNotFound()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageNotFound.set_target_from_instance(source) == True
        assert self.systemStockageNotFound.targetId == 55
        assert self.systemStockageNotFound.targetClassUuid == source.uuid
        assert self.systemStockageNotFound.targetComponentName == source.componentName
        assert self.systemStockageNotFound.targetComponentType == source.componentType
        assert self.systemStockageNotFound.targetSystemId == source.systemId
        assert self.systemStockageNotFound.targetFolderPath == source.folderPath
        assert self.systemStockageNotFound.targetFolderName == source.folderName
        assert self.systemStockageNotFound.targetFolderSize == source.folderSize
        assert self.systemStockageNotFound.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageNotFound.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageNotFound.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageNotFound.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageNotFound.treat() == True
        assert self.systemStockageNotFound.processed == True
        assert self.systemStockageNotFound.untreat() == True
        assert self.systemStockageNotFound.processed == False

        assert self.systemStockageNotFound.lock() == True
        assert self.systemStockageNotFound.set_target_from_instance(source) == False
        assert self.systemStockageNotFound.update({"targetId": 1}) == False
        assert self.systemStockageNotFound.unlock() == True
        assert self.systemStockageNotFound.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageNotFound
        except SystemStockageNotFound as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageAccessError):
            raise self.systemStockageNotFound
        with self.assertRaises(SystemStockageError):
            raise self.systemStockageNotFound
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageNotFound
        with self.assertRaises(FolderAccessError):
            raise self.systemStockageNotFound
        with self.assertRaises(FolderError):
            raise self.systemStockageNotFound
        with self.assertRaises(FolderEvent):
            raise self.systemStockageNotFound
        with self.assertRaises(SystemComponentAccessError):
            raise self.systemStockageNotFound
        with self.assertRaises(SystemComponentError):
            raise self.systemStockageNotFound
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageNotFound
        with self.assertRaises(ClassAccessError):
            raise self.systemStockageNotFound
        with self.assertRaises(ClassAccessEvent):
            raise self.systemStockageNotFound
        with self.assertRaises(ClassError):
            raise self.systemStockageNotFound
        with self.assertRaises(ClassEvent):
            raise self.systemStockageNotFound
        with self.assertRaises(Error):
            raise self.systemStockageNotFound
        with self.assertRaises(Event):
            raise self.systemStockageNotFound
        with self.assertRaises(Exception):
            raise self.systemStockageNotFound

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageNotFound

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageNotFound.__init_from_bytes__(received.to_bytes())
                received = SystemStockageNotFound.__init_from_json__(received.to_json())

        assert received == self.systemStockageNotFound
        assert received.checksum == self.systemStockageNotFound.checksum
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

        target = SystemStockageNotFound(readOnly=False)
        assert target.from_bytes(self.systemStockageNotFound.to_bytes()) == True
        assert target == self.systemStockageNotFound

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageNotFound.to_dict()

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
            alteredSystemStockageNotFound = SystemStockageNotFound(readOnly=False)
            assert alteredSystemStockageNotFound.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageNotFound.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageNotFound.clone(readOnly=False)
        assert clone != self.systemStockageNotFound

        clone._uuid = self.systemStockageNotFound.uuid
        clone._instantiationDatetime = self.systemStockageNotFound.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageNotFound.lastModificationDatetime
        assert clone == self.systemStockageNotFound
        assert self.systemStockageNotFound.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageNotFound.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageNotFound(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageNotFound.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageNotFound.to_dict()) == True
        assert target.checksum == self.systemStockageNotFound.checksum
