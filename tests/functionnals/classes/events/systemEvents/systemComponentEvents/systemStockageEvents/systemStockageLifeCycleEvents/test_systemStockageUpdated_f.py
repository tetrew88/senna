"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageUpdated import *

class Test_systemStockageUpdated_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageUpdated

            attribute:
                systemStockageUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageUpdated(self, readOnly: bool = False):
        return SystemStockageUpdated(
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
            eventType="systemStockageUpdated",
            event="system stockage updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageUpdated",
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
            self.systemStockageUpdated = self.build_systemStockageUpdated()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageUpdated.set_target_from_instance(source) == True
        assert self.systemStockageUpdated.targetId == 55
        assert self.systemStockageUpdated.targetClassUuid == source.uuid
        assert self.systemStockageUpdated.targetComponentName == source.componentName
        assert self.systemStockageUpdated.targetComponentType == source.componentType
        assert self.systemStockageUpdated.targetSystemId == source.systemId
        assert self.systemStockageUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageUpdated.targetFolderName == source.folderName
        assert self.systemStockageUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageUpdated.treat() == True
        assert self.systemStockageUpdated.processed == True
        assert self.systemStockageUpdated.untreat() == True
        assert self.systemStockageUpdated.processed == False

        assert self.systemStockageUpdated.lock() == True
        assert self.systemStockageUpdated.set_target_from_instance(source) == False
        assert self.systemStockageUpdated.update({"targetId": 1}) == False
        assert self.systemStockageUpdated.unlock() == True
        assert self.systemStockageUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageUpdated
        except SystemStockageUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise self.systemStockageUpdated
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageUpdated
        with self.assertRaises(FolderUpdated):
            raise self.systemStockageUpdated
        with self.assertRaises(FolderLifeCycleEvent):
            raise self.systemStockageUpdated
        with self.assertRaises(FolderEvent):
            raise self.systemStockageUpdated
        with self.assertRaises(SystemComponentUpdated):
            raise self.systemStockageUpdated
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.systemStockageUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemStockageUpdated
        with self.assertRaises(ClassEvent):
            raise self.systemStockageUpdated
        with self.assertRaises(Event):
            raise self.systemStockageUpdated
        with self.assertRaises(Exception):
            raise self.systemStockageUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageUpdated.__init_from_bytes__(received.to_bytes())
                received = SystemStockageUpdated.__init_from_json__(received.to_json())

        assert received == self.systemStockageUpdated
        assert received.checksum == self.systemStockageUpdated.checksum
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

        target = SystemStockageUpdated(readOnly=False)
        assert target.from_bytes(self.systemStockageUpdated.to_bytes()) == True
        assert target == self.systemStockageUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageUpdated.to_dict()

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
            alteredSystemStockageUpdated = SystemStockageUpdated(readOnly=False)
            assert alteredSystemStockageUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageUpdated.clone(readOnly=False)
        assert clone != self.systemStockageUpdated

        clone._uuid = self.systemStockageUpdated.uuid
        clone._instantiationDatetime = self.systemStockageUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageUpdated.lastModificationDatetime
        assert clone == self.systemStockageUpdated
        assert self.systemStockageUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageUpdated.to_dict()) == True
        assert target.checksum == self.systemStockageUpdated.checksum
