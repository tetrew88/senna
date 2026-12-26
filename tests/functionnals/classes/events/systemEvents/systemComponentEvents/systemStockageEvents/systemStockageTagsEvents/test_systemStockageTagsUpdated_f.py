"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageTagsEvents.systemStockageTagsUpdated import *

class Test_systemStockageTagsUpdated_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageTagsUpdated

            attribute:
                systemStockageTagsUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageTagsUpdated(self, readOnly: bool = False):
        return SystemStockageTagsUpdated(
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
            eventType="systemStockageTagsUpdated",
            event="system stockage tags updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageTagsUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageTagsUpdated",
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
            self.systemStockageTagsUpdated = self.build_systemStockageTagsUpdated()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageTagsUpdated.set_target_from_instance(source) == True
        assert self.systemStockageTagsUpdated.targetId == 55
        assert self.systemStockageTagsUpdated.targetClassUuid == source.uuid
        assert self.systemStockageTagsUpdated.targetComponentName == source.componentName
        assert self.systemStockageTagsUpdated.targetComponentType == source.componentType
        assert self.systemStockageTagsUpdated.targetSystemId == source.systemId
        assert self.systemStockageTagsUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageTagsUpdated.targetFolderName == source.folderName
        assert self.systemStockageTagsUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageTagsUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTagsUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTagsUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTagsUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageTagsUpdated.treat() == True
        assert self.systemStockageTagsUpdated.processed == True
        assert self.systemStockageTagsUpdated.untreat() == True
        assert self.systemStockageTagsUpdated.processed == False

        assert self.systemStockageTagsUpdated.lock() == True
        assert self.systemStockageTagsUpdated.set_target_from_instance(source) == False
        assert self.systemStockageTagsUpdated.update({"targetId": 1}) == False
        assert self.systemStockageTagsUpdated.unlock() == True
        assert self.systemStockageTagsUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageTagsUpdated
        except SystemStockageTagsUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageTagsEvent):
            raise self.systemStockageTagsUpdated
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageTagsUpdated
        with self.assertRaises(FolderTagsUpdated):
            raise self.systemStockageTagsUpdated
        with self.assertRaises(FolderTagsEvent):
            raise self.systemStockageTagsUpdated
        with self.assertRaises(FolderEvent):
            raise self.systemStockageTagsUpdated
        with self.assertRaises(SystemComponentTagsUpdated):
            raise self.systemStockageTagsUpdated
        with self.assertRaises(SystemComponentTagsEvent):
            raise self.systemStockageTagsUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageTagsUpdated
        with self.assertRaises(ClassTagsEvent):
            raise self.systemStockageTagsUpdated
        with self.assertRaises(ClassEvent):
            raise self.systemStockageTagsUpdated
        with self.assertRaises(Event):
            raise self.systemStockageTagsUpdated
        with self.assertRaises(Exception):
            raise self.systemStockageTagsUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageTagsUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageTagsUpdated.__init_from_bytes__(received.to_bytes())
                received = SystemStockageTagsUpdated.__init_from_json__(received.to_json())

        assert received == self.systemStockageTagsUpdated
        assert received.checksum == self.systemStockageTagsUpdated.checksum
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

        target = SystemStockageTagsUpdated(readOnly=False)
        assert target.from_bytes(self.systemStockageTagsUpdated.to_bytes()) == True
        assert target == self.systemStockageTagsUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageTagsUpdated.to_dict()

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
            alteredSystemStockageTagsUpdated = SystemStockageTagsUpdated(readOnly=False)
            assert alteredSystemStockageTagsUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageTagsUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageTagsUpdated.clone(readOnly=False)
        assert clone != self.systemStockageTagsUpdated

        clone._uuid = self.systemStockageTagsUpdated.uuid
        clone._instantiationDatetime = self.systemStockageTagsUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageTagsUpdated.lastModificationDatetime
        assert clone == self.systemStockageTagsUpdated
        assert self.systemStockageTagsUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageTagsUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageTagsUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageTagsUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageTagsUpdated.to_dict()) == True
        assert target.checksum == self.systemStockageTagsUpdated.checksum
