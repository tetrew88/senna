"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageAlmostFull import *

class Test_systemStockageAlmostFull_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageAlmostFull

            attribute:
                systemStockageAlmostFull: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageAlmostFull(self, readOnly: bool = False):
        return SystemStockageAlmostFull(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="systemStockageAlmostFull",
            event="system stockage almost full",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageAlmostFull",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageAlmostFull",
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
            self.systemStockageAlmostFull = self.build_systemStockageAlmostFull()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageAlmostFull.set_target_from_instance(source) == True
        assert self.systemStockageAlmostFull.targetId == 55
        assert self.systemStockageAlmostFull.targetClassUuid == source.uuid
        assert self.systemStockageAlmostFull.targetComponentName == source.componentName
        assert self.systemStockageAlmostFull.targetComponentType == source.componentType
        assert self.systemStockageAlmostFull.targetSystemId == source.systemId
        assert self.systemStockageAlmostFull.targetFolderPath == source.folderPath
        assert self.systemStockageAlmostFull.targetFolderName == source.folderName
        assert self.systemStockageAlmostFull.targetFolderSize == source.folderSize
        assert self.systemStockageAlmostFull.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageAlmostFull.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageAlmostFull.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageAlmostFull.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageAlmostFull.treat() == True
        assert self.systemStockageAlmostFull.processed == True
        assert self.systemStockageAlmostFull.untreat() == True
        assert self.systemStockageAlmostFull.processed == False

        assert self.systemStockageAlmostFull.lock() == True
        assert self.systemStockageAlmostFull.set_target_from_instance(source) == False
        assert self.systemStockageAlmostFull.update({"targetId": 1}) == False
        assert self.systemStockageAlmostFull.unlock() == True
        assert self.systemStockageAlmostFull.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageAlmostFull
        except SystemStockageAlmostFull as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageStateEvent):
            raise self.systemStockageAlmostFull
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageAlmostFull
        with self.assertRaises(FolderStateEvent):
            raise self.systemStockageAlmostFull
        with self.assertRaises(FolderEvent):
            raise self.systemStockageAlmostFull
        with self.assertRaises(SystemComponentStateEvent):
            raise self.systemStockageAlmostFull
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageAlmostFull
        with self.assertRaises(ClassStateEvent):
            raise self.systemStockageAlmostFull
        with self.assertRaises(ClassEvent):
            raise self.systemStockageAlmostFull
        with self.assertRaises(Event):
            raise self.systemStockageAlmostFull
        with self.assertRaises(Exception):
            raise self.systemStockageAlmostFull

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageAlmostFull

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageAlmostFull.__init_from_bytes__(received.to_bytes())
                received = SystemStockageAlmostFull.__init_from_json__(received.to_json())

        assert received == self.systemStockageAlmostFull
        assert received.checksum == self.systemStockageAlmostFull.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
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

        target = SystemStockageAlmostFull(readOnly=False)
        assert target.from_bytes(self.systemStockageAlmostFull.to_bytes()) == True
        assert target == self.systemStockageAlmostFull

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageAlmostFull.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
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
            alteredSystemStockageAlmostFull = SystemStockageAlmostFull(readOnly=False)
            assert alteredSystemStockageAlmostFull.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageAlmostFull.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageAlmostFull.clone(readOnly=False)
        assert clone != self.systemStockageAlmostFull

        clone._uuid = self.systemStockageAlmostFull.uuid
        clone._instantiationDatetime = self.systemStockageAlmostFull.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageAlmostFull.lastModificationDatetime
        assert clone == self.systemStockageAlmostFull
        assert self.systemStockageAlmostFull.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageAlmostFull.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageAlmostFull(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageAlmostFull.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageAlmostFull.to_dict()) == True
        assert target.checksum == self.systemStockageAlmostFull.checksum
