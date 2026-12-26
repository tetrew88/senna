"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.systemStockageAccessDenied import *

class Test_systemStockageAccessDenied_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageAccessDenied

            attribute:
                systemStockageAccessDenied: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageAccessDenied(self, readOnly: bool = False):
        return SystemStockageAccessDenied(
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
            eventType="systemStockageAccessDenied",
            event="system stockage access denied",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageAccessDenied",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageAccessDenied",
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
            self.systemStockageAccessDenied = self.build_systemStockageAccessDenied()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageAccessDenied.set_target_from_instance(source) == True
        assert self.systemStockageAccessDenied.targetId == 55
        assert self.systemStockageAccessDenied.targetClassUuid == source.uuid
        assert self.systemStockageAccessDenied.targetComponentName == source.componentName
        assert self.systemStockageAccessDenied.targetComponentType == source.componentType
        assert self.systemStockageAccessDenied.targetSystemId == source.systemId
        assert self.systemStockageAccessDenied.targetFolderPath == source.folderPath
        assert self.systemStockageAccessDenied.targetFolderName == source.folderName
        assert self.systemStockageAccessDenied.targetFolderSize == source.folderSize
        assert self.systemStockageAccessDenied.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageAccessDenied.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageAccessDenied.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageAccessDenied.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageAccessDenied.treat() == True
        assert self.systemStockageAccessDenied.processed == True
        assert self.systemStockageAccessDenied.untreat() == True
        assert self.systemStockageAccessDenied.processed == False

        assert self.systemStockageAccessDenied.lock() == True
        assert self.systemStockageAccessDenied.set_target_from_instance(source) == False
        assert self.systemStockageAccessDenied.update({"targetId": 1}) == False
        assert self.systemStockageAccessDenied.unlock() == True
        assert self.systemStockageAccessDenied.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageAccessDenied
        except SystemStockageAccessDenied as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageAccessError):
            raise self.systemStockageAccessDenied
        with self.assertRaises(SystemStockageError):
            raise self.systemStockageAccessDenied
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageAccessDenied
        with self.assertRaises(FolderAccessDenied):
            raise self.systemStockageAccessDenied
        with self.assertRaises(FolderAccessError):
            raise self.systemStockageAccessDenied
        with self.assertRaises(FolderError):
            raise self.systemStockageAccessDenied
        with self.assertRaises(FolderEvent):
            raise self.systemStockageAccessDenied
        with self.assertRaises(SystemComponentAccessDenied):
            raise self.systemStockageAccessDenied
        with self.assertRaises(SystemComponentAccessError):
            raise self.systemStockageAccessDenied
        with self.assertRaises(SystemComponentError):
            raise self.systemStockageAccessDenied
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageAccessDenied
        with self.assertRaises(ClassAccessError):
            raise self.systemStockageAccessDenied
        with self.assertRaises(ClassAccessEvent):
            raise self.systemStockageAccessDenied
        with self.assertRaises(ClassError):
            raise self.systemStockageAccessDenied
        with self.assertRaises(ClassEvent):
            raise self.systemStockageAccessDenied
        with self.assertRaises(Error):
            raise self.systemStockageAccessDenied
        with self.assertRaises(Event):
            raise self.systemStockageAccessDenied
        with self.assertRaises(Exception):
            raise self.systemStockageAccessDenied

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageAccessDenied

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageAccessDenied.__init_from_bytes__(received.to_bytes())
                received = SystemStockageAccessDenied.__init_from_json__(received.to_json())

        assert received == self.systemStockageAccessDenied
        assert received.checksum == self.systemStockageAccessDenied.checksum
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

        target = SystemStockageAccessDenied(readOnly=False)
        assert target.from_bytes(self.systemStockageAccessDenied.to_bytes()) == True
        assert target == self.systemStockageAccessDenied

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageAccessDenied.to_dict()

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
            alteredSystemStockageAccessDenied = SystemStockageAccessDenied(readOnly=False)
            assert alteredSystemStockageAccessDenied.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageAccessDenied.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageAccessDenied.clone(readOnly=False)
        assert clone != self.systemStockageAccessDenied

        clone._uuid = self.systemStockageAccessDenied.uuid
        clone._instantiationDatetime = self.systemStockageAccessDenied.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageAccessDenied.lastModificationDatetime
        assert clone == self.systemStockageAccessDenied
        assert self.systemStockageAccessDenied.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageAccessDenied.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageAccessDenied(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageAccessDenied.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageAccessDenied.to_dict()) == True
        assert target.checksum == self.systemStockageAccessDenied.checksum
