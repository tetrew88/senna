"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.systemStockageAccessError import *

class Test_systemStockageAccessError_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageAccessError

            attribute:
                systemStockageAccessError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageAccessError(self, readOnly: bool = False):
        return SystemStockageAccessError(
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
            eventType="systemStockageAccessError",
            event="system stockage access error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageAccessError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageAccessError",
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
            self.systemStockageAccessError = self.build_systemStockageAccessError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageAccessError.set_target_from_instance(source) == True
        assert self.systemStockageAccessError.targetId == 55
        assert self.systemStockageAccessError.targetClassUuid == source.uuid
        assert self.systemStockageAccessError.targetComponentName == source.componentName
        assert self.systemStockageAccessError.targetComponentType == source.componentType
        assert self.systemStockageAccessError.targetSystemId == source.systemId
        assert self.systemStockageAccessError.targetFolderPath == source.folderPath
        assert self.systemStockageAccessError.targetFolderName == source.folderName
        assert self.systemStockageAccessError.targetFolderSize == source.folderSize
        assert self.systemStockageAccessError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageAccessError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageAccessError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageAccessError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageAccessError.treat() == True
        assert self.systemStockageAccessError.processed == True
        assert self.systemStockageAccessError.untreat() == True
        assert self.systemStockageAccessError.processed == False

        assert self.systemStockageAccessError.lock() == True
        assert self.systemStockageAccessError.set_target_from_instance(source) == False
        assert self.systemStockageAccessError.update({"targetId": 1}) == False
        assert self.systemStockageAccessError.unlock() == True
        assert self.systemStockageAccessError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageAccessError
        except SystemStockageAccessError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageError):
            raise self.systemStockageAccessError
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageAccessError
        with self.assertRaises(FolderAccessError):
            raise self.systemStockageAccessError
        with self.assertRaises(FolderError):
            raise self.systemStockageAccessError
        with self.assertRaises(FolderEvent):
            raise self.systemStockageAccessError
        with self.assertRaises(SystemComponentAccessError):
            raise self.systemStockageAccessError
        with self.assertRaises(SystemComponentError):
            raise self.systemStockageAccessError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageAccessError
        with self.assertRaises(ClassAccessError):
            raise self.systemStockageAccessError
        with self.assertRaises(ClassAccessEvent):
            raise self.systemStockageAccessError
        with self.assertRaises(ClassError):
            raise self.systemStockageAccessError
        with self.assertRaises(ClassEvent):
            raise self.systemStockageAccessError
        with self.assertRaises(Error):
            raise self.systemStockageAccessError
        with self.assertRaises(Event):
            raise self.systemStockageAccessError
        with self.assertRaises(Exception):
            raise self.systemStockageAccessError

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageAccessError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageAccessError.__init_from_bytes__(received.to_bytes())
                received = SystemStockageAccessError.__init_from_json__(received.to_json())

        assert received == self.systemStockageAccessError
        assert received.checksum == self.systemStockageAccessError.checksum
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

        target = SystemStockageAccessError(readOnly=False)
        assert target.from_bytes(self.systemStockageAccessError.to_bytes()) == True
        assert target == self.systemStockageAccessError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageAccessError.to_dict()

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
            alteredSystemStockageAccessError = SystemStockageAccessError(readOnly=False)
            assert alteredSystemStockageAccessError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageAccessError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageAccessError.clone(readOnly=False)
        assert clone != self.systemStockageAccessError

        clone._uuid = self.systemStockageAccessError.uuid
        clone._instantiationDatetime = self.systemStockageAccessError.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageAccessError.lastModificationDatetime
        assert clone == self.systemStockageAccessError
        assert self.systemStockageAccessError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageAccessError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageAccessError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageAccessError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageAccessError.to_dict()) == True
        assert target.checksum == self.systemStockageAccessError.checksum
