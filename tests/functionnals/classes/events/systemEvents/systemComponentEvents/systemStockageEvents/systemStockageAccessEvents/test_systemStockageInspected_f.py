"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageAccessEvents.systemStockageInspected import *

class Test_systemStockageInspected_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageInspected

            attribute:
                systemStockageInspected: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageInspected(self, readOnly: bool = False):
        return SystemStockageInspected(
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
            eventType="systemStockageInspected",
            event="system stockage inspected",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageInspected",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageInspected",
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
            self.systemStockageInspected = self.build_systemStockageInspected()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageInspected.set_target_from_instance(source) == True
        assert self.systemStockageInspected.targetId == 55
        assert self.systemStockageInspected.targetClassUuid == source.uuid
        assert self.systemStockageInspected.targetComponentName == source.componentName
        assert self.systemStockageInspected.targetComponentType == source.componentType
        assert self.systemStockageInspected.targetSystemId == source.systemId
        assert self.systemStockageInspected.targetFolderPath == source.folderPath
        assert self.systemStockageInspected.targetFolderName == source.folderName
        assert self.systemStockageInspected.targetFolderSize == source.folderSize
        assert self.systemStockageInspected.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageInspected.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageInspected.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageInspected.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageInspected.treat() == True
        assert self.systemStockageInspected.processed == True
        assert self.systemStockageInspected.untreat() == True
        assert self.systemStockageInspected.processed == False

        assert self.systemStockageInspected.lock() == True
        assert self.systemStockageInspected.set_target_from_instance(source) == False
        assert self.systemStockageInspected.update({"targetId": 1}) == False
        assert self.systemStockageInspected.unlock() == True
        assert self.systemStockageInspected.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageInspected
        except SystemStockageInspected as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageAccessEvent):
            raise self.systemStockageInspected
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageInspected
        with self.assertRaises(FolderInspected):
            raise self.systemStockageInspected
        with self.assertRaises(FolderAccessEvent):
            raise self.systemStockageInspected
        with self.assertRaises(FolderEvent):
            raise self.systemStockageInspected
        with self.assertRaises(SystemComponentInspected):
            raise self.systemStockageInspected
        with self.assertRaises(SystemComponentAccessEvent):
            raise self.systemStockageInspected
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageInspected
        with self.assertRaises(ClassAccessEvent):
            raise self.systemStockageInspected
        with self.assertRaises(ClassEvent):
            raise self.systemStockageInspected
        with self.assertRaises(Event):
            raise self.systemStockageInspected
        with self.assertRaises(Exception):
            raise self.systemStockageInspected

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageInspected

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageInspected.__init_from_bytes__(received.to_bytes())
                received = SystemStockageInspected.__init_from_json__(received.to_json())

        assert received == self.systemStockageInspected
        assert received.checksum == self.systemStockageInspected.checksum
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

        target = SystemStockageInspected(readOnly=False)
        assert target.from_bytes(self.systemStockageInspected.to_bytes()) == True
        assert target == self.systemStockageInspected

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageInspected.to_dict()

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
            alteredSystemStockageInspected = SystemStockageInspected(readOnly=False)
            assert alteredSystemStockageInspected.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageInspected.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageInspected.clone(readOnly=False)
        assert clone != self.systemStockageInspected

        clone._uuid = self.systemStockageInspected.uuid
        clone._instantiationDatetime = self.systemStockageInspected.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageInspected.lastModificationDatetime
        assert clone == self.systemStockageInspected
        assert self.systemStockageInspected.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageInspected.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageInspected(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageInspected.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageInspected.to_dict()) == True
        assert target.checksum == self.systemStockageInspected.checksum
