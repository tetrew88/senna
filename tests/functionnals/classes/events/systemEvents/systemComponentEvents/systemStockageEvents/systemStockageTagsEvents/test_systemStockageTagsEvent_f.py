"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageTagsEvents.systemStockageTagsEvent import *

class Test_systemStockageTagsEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageTagsEvent

            attribute:
                systemStockageTagsEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageTagsEvent(self, readOnly: bool = False):
        return SystemStockageTagsEvent(
            id=1,
            tagAction="added",
            targetTag="office",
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
            eventType="systemStockageTagsEvent",
            event="system stockage tags event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageTagsEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageTagsEvent",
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
            self.systemStockageTagsEvent = self.build_systemStockageTagsEvent()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageTagsEvent.set_target_from_instance(source) == True
        assert self.systemStockageTagsEvent.targetId == 55
        assert self.systemStockageTagsEvent.targetClassUuid == source.uuid
        assert self.systemStockageTagsEvent.targetComponentName == source.componentName
        assert self.systemStockageTagsEvent.targetComponentType == source.componentType
        assert self.systemStockageTagsEvent.targetSystemId == source.systemId
        assert self.systemStockageTagsEvent.targetFolderPath == source.folderPath
        assert self.systemStockageTagsEvent.targetFolderName == source.folderName
        assert self.systemStockageTagsEvent.targetFolderSize == source.folderSize
        assert self.systemStockageTagsEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTagsEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTagsEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTagsEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageTagsEvent.treat() == True
        assert self.systemStockageTagsEvent.processed == True
        assert self.systemStockageTagsEvent.untreat() == True
        assert self.systemStockageTagsEvent.processed == False

        assert self.systemStockageTagsEvent.lock() == True
        assert self.systemStockageTagsEvent.set_target_from_instance(source) == False
        assert self.systemStockageTagsEvent.update({"targetId": 1}) == False
        assert self.systemStockageTagsEvent.unlock() == True
        assert self.systemStockageTagsEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageTagsEvent
        except SystemStockageTagsEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageTagsEvent
        with self.assertRaises(FolderTagsEvent):
            raise self.systemStockageTagsEvent
        with self.assertRaises(FolderEvent):
            raise self.systemStockageTagsEvent
        with self.assertRaises(SystemComponentTagsEvent):
            raise self.systemStockageTagsEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageTagsEvent
        with self.assertRaises(ClassTagsEvent):
            raise self.systemStockageTagsEvent
        with self.assertRaises(ClassEvent):
            raise self.systemStockageTagsEvent
        with self.assertRaises(Event):
            raise self.systemStockageTagsEvent
        with self.assertRaises(Exception):
            raise self.systemStockageTagsEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageTagsEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageTagsEvent.__init_from_bytes__(received.to_bytes())
                received = SystemStockageTagsEvent.__init_from_json__(received.to_json())

        assert received == self.systemStockageTagsEvent
        assert received.checksum == self.systemStockageTagsEvent.checksum
        assert received.tagAction == "added"
        assert received.targetTag == "office"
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

        target = SystemStockageTagsEvent(readOnly=False)
        assert target.from_bytes(self.systemStockageTagsEvent.to_bytes()) == True
        assert target == self.systemStockageTagsEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageTagsEvent.to_dict()

        for key, alteredValue in [
            ("tagAction", "removed"),
            ("targetTag", "home"),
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
            alteredSystemStockageTagsEvent = SystemStockageTagsEvent(readOnly=False)
            assert alteredSystemStockageTagsEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageTagsEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageTagsEvent.clone(readOnly=False)
        assert clone != self.systemStockageTagsEvent

        clone._uuid = self.systemStockageTagsEvent.uuid
        clone._instantiationDatetime = self.systemStockageTagsEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageTagsEvent.lastModificationDatetime
        assert clone == self.systemStockageTagsEvent
        assert self.systemStockageTagsEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageTagsEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageTagsEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageTagsEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageTagsEvent.to_dict()) == True
        assert target.checksum == self.systemStockageTagsEvent.checksum
