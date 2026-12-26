"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageTagsEvents.systemStockageTagRemoved import *

class Test_systemStockageTagRemoved_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageTagRemoved

            attribute:
                systemStockageTagRemoved: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageTagRemoved(self, readOnly: bool = False):
        return SystemStockageTagRemoved(
            id=1,
            targetTag="office",
            tagAction="added",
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
            eventType="systemStockageTagRemoved",
            event="system stockage tag removed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageTagRemoved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageTagRemoved",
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
            self.systemStockageTagRemoved = self.build_systemStockageTagRemoved()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageTagRemoved.set_target_from_instance(source) == True
        assert self.systemStockageTagRemoved.targetId == 55
        assert self.systemStockageTagRemoved.targetClassUuid == source.uuid
        assert self.systemStockageTagRemoved.targetComponentName == source.componentName
        assert self.systemStockageTagRemoved.targetComponentType == source.componentType
        assert self.systemStockageTagRemoved.targetSystemId == source.systemId
        assert self.systemStockageTagRemoved.targetFolderPath == source.folderPath
        assert self.systemStockageTagRemoved.targetFolderName == source.folderName
        assert self.systemStockageTagRemoved.targetFolderSize == source.folderSize
        assert self.systemStockageTagRemoved.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTagRemoved.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTagRemoved.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTagRemoved.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageTagRemoved.treat() == True
        assert self.systemStockageTagRemoved.processed == True
        assert self.systemStockageTagRemoved.untreat() == True
        assert self.systemStockageTagRemoved.processed == False

        assert self.systemStockageTagRemoved.lock() == True
        assert self.systemStockageTagRemoved.set_target_from_instance(source) == False
        assert self.systemStockageTagRemoved.update({"targetId": 1}) == False
        assert self.systemStockageTagRemoved.unlock() == True
        assert self.systemStockageTagRemoved.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageTagRemoved
        except SystemStockageTagRemoved as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageTagsEvent):
            raise self.systemStockageTagRemoved
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageTagRemoved
        with self.assertRaises(FolderTagRemoved):
            raise self.systemStockageTagRemoved
        with self.assertRaises(FolderTagsEvent):
            raise self.systemStockageTagRemoved
        with self.assertRaises(FolderEvent):
            raise self.systemStockageTagRemoved
        with self.assertRaises(SystemComponentTagRemoved):
            raise self.systemStockageTagRemoved
        with self.assertRaises(SystemComponentTagsEvent):
            raise self.systemStockageTagRemoved
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageTagRemoved
        with self.assertRaises(ClassTagsEvent):
            raise self.systemStockageTagRemoved
        with self.assertRaises(ClassEvent):
            raise self.systemStockageTagRemoved
        with self.assertRaises(Event):
            raise self.systemStockageTagRemoved
        with self.assertRaises(Exception):
            raise self.systemStockageTagRemoved

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageTagRemoved

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageTagRemoved.__init_from_bytes__(received.to_bytes())
                received = SystemStockageTagRemoved.__init_from_json__(received.to_json())

        assert received == self.systemStockageTagRemoved
        assert received.checksum == self.systemStockageTagRemoved.checksum
        assert received.targetTag == "office"
        assert received.tagAction == "added"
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

        target = SystemStockageTagRemoved(readOnly=False)
        assert target.from_bytes(self.systemStockageTagRemoved.to_bytes()) == True
        assert target == self.systemStockageTagRemoved

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageTagRemoved.to_dict()

        for key, alteredValue in [
            ("targetTag", "home"),
            ("tagAction", "removed"),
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
            alteredSystemStockageTagRemoved = SystemStockageTagRemoved(readOnly=False)
            assert alteredSystemStockageTagRemoved.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageTagRemoved.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageTagRemoved.clone(readOnly=False)
        assert clone != self.systemStockageTagRemoved

        clone._uuid = self.systemStockageTagRemoved.uuid
        clone._instantiationDatetime = self.systemStockageTagRemoved.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageTagRemoved.lastModificationDatetime
        assert clone == self.systemStockageTagRemoved
        assert self.systemStockageTagRemoved.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageTagRemoved.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageTagRemoved(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageTagRemoved.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageTagRemoved.to_dict()) == True
        assert target.checksum == self.systemStockageTagRemoved.checksum
