"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageInitialized import *

class Test_systemStockageInitialized_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageInitialized

            attribute:
                systemStockageInitialized: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageInitialized(self, readOnly: bool = False):
        return SystemStockageInitialized(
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
            eventType="systemStockageInitialized",
            event="system stockage initialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageInitialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageInitialized",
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
            self.systemStockageInitialized = self.build_systemStockageInitialized()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageInitialized.set_target_from_instance(source) == True
        assert self.systemStockageInitialized.targetId == 55
        assert self.systemStockageInitialized.targetClassUuid == source.uuid
        assert self.systemStockageInitialized.targetComponentName == source.componentName
        assert self.systemStockageInitialized.targetComponentType == source.componentType
        assert self.systemStockageInitialized.targetSystemId == source.systemId
        assert self.systemStockageInitialized.targetFolderPath == source.folderPath
        assert self.systemStockageInitialized.targetFolderName == source.folderName
        assert self.systemStockageInitialized.targetFolderSize == source.folderSize
        assert self.systemStockageInitialized.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageInitialized.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageInitialized.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageInitialized.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageInitialized.treat() == True
        assert self.systemStockageInitialized.processed == True
        assert self.systemStockageInitialized.untreat() == True
        assert self.systemStockageInitialized.processed == False

        assert self.systemStockageInitialized.lock() == True
        assert self.systemStockageInitialized.set_target_from_instance(source) == False
        assert self.systemStockageInitialized.update({"targetId": 1}) == False
        assert self.systemStockageInitialized.unlock() == True
        assert self.systemStockageInitialized.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageInitialized
        except SystemStockageInitialized as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise self.systemStockageInitialized
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageInitialized
        with self.assertRaises(FolderInitialized):
            raise self.systemStockageInitialized
        with self.assertRaises(FolderLifeCycleEvent):
            raise self.systemStockageInitialized
        with self.assertRaises(FolderEvent):
            raise self.systemStockageInitialized
        with self.assertRaises(SystemComponentInitialized):
            raise self.systemStockageInitialized
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.systemStockageInitialized
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageInitialized
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemStockageInitialized
        with self.assertRaises(ClassEvent):
            raise self.systemStockageInitialized
        with self.assertRaises(Event):
            raise self.systemStockageInitialized
        with self.assertRaises(Exception):
            raise self.systemStockageInitialized

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageInitialized

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageInitialized.__init_from_bytes__(received.to_bytes())
                received = SystemStockageInitialized.__init_from_json__(received.to_json())

        assert received == self.systemStockageInitialized
        assert received.checksum == self.systemStockageInitialized.checksum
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

        target = SystemStockageInitialized(readOnly=False)
        assert target.from_bytes(self.systemStockageInitialized.to_bytes()) == True
        assert target == self.systemStockageInitialized

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageInitialized.to_dict()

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
            alteredSystemStockageInitialized = SystemStockageInitialized(readOnly=False)
            assert alteredSystemStockageInitialized.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageInitialized.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageInitialized.clone(readOnly=False)
        assert clone != self.systemStockageInitialized

        clone._uuid = self.systemStockageInitialized.uuid
        clone._instantiationDatetime = self.systemStockageInitialized.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageInitialized.lastModificationDatetime
        assert clone == self.systemStockageInitialized
        assert self.systemStockageInitialized.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageInitialized.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageInitialized(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageInitialized.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageInitialized.to_dict()) == True
        assert target.checksum == self.systemStockageInitialized.checksum
