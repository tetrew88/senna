"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageRefreshed import *

class Test_systemStockageRefreshed_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageRefreshed

            attribute:
                systemStockageRefreshed: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageRefreshed(self, readOnly: bool = False):
        return SystemStockageRefreshed(
            id=1,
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
            eventType="systemStockageRefreshed",
            event="system stockage refreshed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageRefreshed",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageRefreshed",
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
            self.systemStockageRefreshed = self.build_systemStockageRefreshed()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageRefreshed.set_target_from_instance(source) == True
        assert self.systemStockageRefreshed.targetId == 55
        assert self.systemStockageRefreshed.targetClassUuid == source.uuid
        assert self.systemStockageRefreshed.targetComponentName == source.componentName
        assert self.systemStockageRefreshed.targetComponentType == source.componentType
        assert self.systemStockageRefreshed.targetSystemId == source.systemId
        assert self.systemStockageRefreshed.targetFolderPath == source.folderPath
        assert self.systemStockageRefreshed.targetFolderName == source.folderName
        assert self.systemStockageRefreshed.targetFolderSize == source.folderSize
        assert self.systemStockageRefreshed.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageRefreshed.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageRefreshed.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageRefreshed.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageRefreshed.treat() == True
        assert self.systemStockageRefreshed.processed == True
        assert self.systemStockageRefreshed.untreat() == True
        assert self.systemStockageRefreshed.processed == False

        assert self.systemStockageRefreshed.lock() == True
        assert self.systemStockageRefreshed.set_target_from_instance(source) == False
        assert self.systemStockageRefreshed.update({"targetId": 1}) == False
        assert self.systemStockageRefreshed.unlock() == True
        assert self.systemStockageRefreshed.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageRefreshed
        except SystemStockageRefreshed as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise self.systemStockageRefreshed
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageRefreshed
        with self.assertRaises(FolderLifeCycleEvent):
            raise self.systemStockageRefreshed
        with self.assertRaises(FolderEvent):
            raise self.systemStockageRefreshed
        with self.assertRaises(SystemComponentRefreshed):
            raise self.systemStockageRefreshed
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.systemStockageRefreshed
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageRefreshed
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemStockageRefreshed
        with self.assertRaises(ClassEvent):
            raise self.systemStockageRefreshed
        with self.assertRaises(Event):
            raise self.systemStockageRefreshed
        with self.assertRaises(Exception):
            raise self.systemStockageRefreshed

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageRefreshed

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageRefreshed.__init_from_bytes__(received.to_bytes())
                received = SystemStockageRefreshed.__init_from_json__(received.to_json())

        assert received == self.systemStockageRefreshed
        assert received.checksum == self.systemStockageRefreshed.checksum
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

        target = SystemStockageRefreshed(readOnly=False)
        assert target.from_bytes(self.systemStockageRefreshed.to_bytes()) == True
        assert target == self.systemStockageRefreshed

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageRefreshed.to_dict()

        for key, alteredValue in [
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
            alteredSystemStockageRefreshed = SystemStockageRefreshed(readOnly=False)
            assert alteredSystemStockageRefreshed.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageRefreshed.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageRefreshed.clone(readOnly=False)
        assert clone != self.systemStockageRefreshed

        clone._uuid = self.systemStockageRefreshed.uuid
        clone._instantiationDatetime = self.systemStockageRefreshed.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageRefreshed.lastModificationDatetime
        assert clone == self.systemStockageRefreshed
        assert self.systemStockageRefreshed.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageRefreshed.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageRefreshed(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageRefreshed.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageRefreshed.to_dict()) == True
        assert target.checksum == self.systemStockageRefreshed.checksum
