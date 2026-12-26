"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageTimeToLiveResetted import *

class Test_systemStockageTimeToLiveResetted_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageTimeToLiveResetted

            attribute:
                systemStockageTimeToLiveResetted: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageTimeToLiveResetted(self, readOnly: bool = False):
        return SystemStockageTimeToLiveResetted(
            id=1,
            oldTimeToLive=10,
            newTimeToLive=30,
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
            eventType="systemStockageTimeToLiveResetted",
            event="system stockage time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageTimeToLiveResetted",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageTimeToLiveResetted",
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
            self.systemStockageTimeToLiveResetted = self.build_systemStockageTimeToLiveResetted()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageTimeToLiveResetted.set_target_from_instance(source) == True
        assert self.systemStockageTimeToLiveResetted.targetId == 55
        assert self.systemStockageTimeToLiveResetted.targetClassUuid == source.uuid
        assert self.systemStockageTimeToLiveResetted.targetComponentName == source.componentName
        assert self.systemStockageTimeToLiveResetted.targetComponentType == source.componentType
        assert self.systemStockageTimeToLiveResetted.targetSystemId == source.systemId
        assert self.systemStockageTimeToLiveResetted.targetFolderPath == source.folderPath
        assert self.systemStockageTimeToLiveResetted.targetFolderName == source.folderName
        assert self.systemStockageTimeToLiveResetted.targetFolderSize == source.folderSize
        assert self.systemStockageTimeToLiveResetted.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTimeToLiveResetted.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTimeToLiveResetted.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTimeToLiveResetted.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageTimeToLiveResetted.treat() == True
        assert self.systemStockageTimeToLiveResetted.processed == True
        assert self.systemStockageTimeToLiveResetted.untreat() == True
        assert self.systemStockageTimeToLiveResetted.processed == False

        assert self.systemStockageTimeToLiveResetted.lock() == True
        assert self.systemStockageTimeToLiveResetted.set_target_from_instance(source) == False
        assert self.systemStockageTimeToLiveResetted.update({"targetId": 1}) == False
        assert self.systemStockageTimeToLiveResetted.unlock() == True
        assert self.systemStockageTimeToLiveResetted.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageTimeToLiveResetted
        except SystemStockageTimeToLiveResetted as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageTimeToLiveUpdated):
            raise self.systemStockageTimeToLiveResetted
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise self.systemStockageTimeToLiveResetted
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageTimeToLiveResetted
        with self.assertRaises(FolderTimeToLiveResetted):
            raise self.systemStockageTimeToLiveResetted
        with self.assertRaises(FolderTimeToLiveUpdated):
            raise self.systemStockageTimeToLiveResetted
        with self.assertRaises(FolderLifeCycleEvent):
            raise self.systemStockageTimeToLiveResetted
        with self.assertRaises(FolderEvent):
            raise self.systemStockageTimeToLiveResetted
        with self.assertRaises(SystemComponentTimeToLiveResetted):
            raise self.systemStockageTimeToLiveResetted
        with self.assertRaises(SystemComponentTimeToLiveUpdated):
            raise self.systemStockageTimeToLiveResetted
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.systemStockageTimeToLiveResetted
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageTimeToLiveResetted
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemStockageTimeToLiveResetted
        with self.assertRaises(ClassEvent):
            raise self.systemStockageTimeToLiveResetted
        with self.assertRaises(Event):
            raise self.systemStockageTimeToLiveResetted
        with self.assertRaises(Exception):
            raise self.systemStockageTimeToLiveResetted

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageTimeToLiveResetted

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageTimeToLiveResetted.__init_from_bytes__(received.to_bytes())
                received = SystemStockageTimeToLiveResetted.__init_from_json__(received.to_json())

        assert received == self.systemStockageTimeToLiveResetted
        assert received.checksum == self.systemStockageTimeToLiveResetted.checksum
        assert received.oldTimeToLive == 10
        assert received.newTimeToLive == 30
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

        target = SystemStockageTimeToLiveResetted(readOnly=False)
        assert target.from_bytes(self.systemStockageTimeToLiveResetted.to_bytes()) == True
        assert target == self.systemStockageTimeToLiveResetted

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageTimeToLiveResetted.to_dict()

        for key, alteredValue in [
            ("oldTimeToLive", 20),
            ("newTimeToLive", 40),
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
            alteredSystemStockageTimeToLiveResetted = SystemStockageTimeToLiveResetted(readOnly=False)
            assert alteredSystemStockageTimeToLiveResetted.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageTimeToLiveResetted.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageTimeToLiveResetted.clone(readOnly=False)
        assert clone != self.systemStockageTimeToLiveResetted

        clone._uuid = self.systemStockageTimeToLiveResetted.uuid
        clone._instantiationDatetime = self.systemStockageTimeToLiveResetted.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageTimeToLiveResetted.lastModificationDatetime
        assert clone == self.systemStockageTimeToLiveResetted
        assert self.systemStockageTimeToLiveResetted.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageTimeToLiveResetted.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageTimeToLiveResetted(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageTimeToLiveResetted.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageTimeToLiveResetted.to_dict()) == True
        assert target.checksum == self.systemStockageTimeToLiveResetted.checksum
