"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageTimeToLiveUpdated import *

class Test_systemStockageTimeToLiveUpdated_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageTimeToLiveUpdated

            attribute:
                systemStockageTimeToLiveUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageTimeToLiveUpdated(self, readOnly: bool = False):
        return SystemStockageTimeToLiveUpdated(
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
            eventType="systemStockageTimeToLiveUpdated",
            event="system stockage time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageTimeToLiveUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageTimeToLiveUpdated",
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
            self.systemStockageTimeToLiveUpdated = self.build_systemStockageTimeToLiveUpdated()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageTimeToLiveUpdated.set_target_from_instance(source) == True
        assert self.systemStockageTimeToLiveUpdated.targetId == 55
        assert self.systemStockageTimeToLiveUpdated.targetClassUuid == source.uuid
        assert self.systemStockageTimeToLiveUpdated.targetComponentName == source.componentName
        assert self.systemStockageTimeToLiveUpdated.targetComponentType == source.componentType
        assert self.systemStockageTimeToLiveUpdated.targetSystemId == source.systemId
        assert self.systemStockageTimeToLiveUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageTimeToLiveUpdated.targetFolderName == source.folderName
        assert self.systemStockageTimeToLiveUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageTimeToLiveUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTimeToLiveUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTimeToLiveUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTimeToLiveUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageTimeToLiveUpdated.treat() == True
        assert self.systemStockageTimeToLiveUpdated.processed == True
        assert self.systemStockageTimeToLiveUpdated.untreat() == True
        assert self.systemStockageTimeToLiveUpdated.processed == False

        assert self.systemStockageTimeToLiveUpdated.lock() == True
        assert self.systemStockageTimeToLiveUpdated.set_target_from_instance(source) == False
        assert self.systemStockageTimeToLiveUpdated.update({"targetId": 1}) == False
        assert self.systemStockageTimeToLiveUpdated.unlock() == True
        assert self.systemStockageTimeToLiveUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageTimeToLiveUpdated
        except SystemStockageTimeToLiveUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise self.systemStockageTimeToLiveUpdated
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageTimeToLiveUpdated
        with self.assertRaises(FolderTimeToLiveUpdated):
            raise self.systemStockageTimeToLiveUpdated
        with self.assertRaises(FolderLifeCycleEvent):
            raise self.systemStockageTimeToLiveUpdated
        with self.assertRaises(FolderEvent):
            raise self.systemStockageTimeToLiveUpdated
        with self.assertRaises(SystemComponentTimeToLiveUpdated):
            raise self.systemStockageTimeToLiveUpdated
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.systemStockageTimeToLiveUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageTimeToLiveUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemStockageTimeToLiveUpdated
        with self.assertRaises(ClassEvent):
            raise self.systemStockageTimeToLiveUpdated
        with self.assertRaises(Event):
            raise self.systemStockageTimeToLiveUpdated
        with self.assertRaises(Exception):
            raise self.systemStockageTimeToLiveUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageTimeToLiveUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageTimeToLiveUpdated.__init_from_bytes__(received.to_bytes())
                received = SystemStockageTimeToLiveUpdated.__init_from_json__(received.to_json())

        assert received == self.systemStockageTimeToLiveUpdated
        assert received.checksum == self.systemStockageTimeToLiveUpdated.checksum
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

        target = SystemStockageTimeToLiveUpdated(readOnly=False)
        assert target.from_bytes(self.systemStockageTimeToLiveUpdated.to_bytes()) == True
        assert target == self.systemStockageTimeToLiveUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageTimeToLiveUpdated.to_dict()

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
            alteredSystemStockageTimeToLiveUpdated = SystemStockageTimeToLiveUpdated(readOnly=False)
            assert alteredSystemStockageTimeToLiveUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageTimeToLiveUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageTimeToLiveUpdated.clone(readOnly=False)
        assert clone != self.systemStockageTimeToLiveUpdated

        clone._uuid = self.systemStockageTimeToLiveUpdated.uuid
        clone._instantiationDatetime = self.systemStockageTimeToLiveUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageTimeToLiveUpdated.lastModificationDatetime
        assert clone == self.systemStockageTimeToLiveUpdated
        assert self.systemStockageTimeToLiveUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageTimeToLiveUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageTimeToLiveUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageTimeToLiveUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageTimeToLiveUpdated.to_dict()) == True
        assert target.checksum == self.systemStockageTimeToLiveUpdated.checksum
