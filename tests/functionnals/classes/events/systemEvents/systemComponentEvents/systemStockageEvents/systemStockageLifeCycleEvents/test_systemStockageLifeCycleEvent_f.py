"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageLifeCycleEvent import *

class Test_systemStockageLifeCycleEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageLifeCycleEvent

            attribute:
                systemStockageLifeCycleEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageLifeCycleEvent(self, readOnly: bool = False):
        return SystemStockageLifeCycleEvent(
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
            eventType="systemStockageLifeCycleEvent",
            event="system stockage life cycle event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageLifeCycleEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageLifeCycleEvent",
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
            self.systemStockageLifeCycleEvent = self.build_systemStockageLifeCycleEvent()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageLifeCycleEvent.set_target_from_instance(source) == True
        assert self.systemStockageLifeCycleEvent.targetId == 55
        assert self.systemStockageLifeCycleEvent.targetClassUuid == source.uuid
        assert self.systemStockageLifeCycleEvent.targetComponentName == source.componentName
        assert self.systemStockageLifeCycleEvent.targetComponentType == source.componentType
        assert self.systemStockageLifeCycleEvent.targetSystemId == source.systemId
        assert self.systemStockageLifeCycleEvent.targetFolderPath == source.folderPath
        assert self.systemStockageLifeCycleEvent.targetFolderName == source.folderName
        assert self.systemStockageLifeCycleEvent.targetFolderSize == source.folderSize
        assert self.systemStockageLifeCycleEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageLifeCycleEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageLifeCycleEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageLifeCycleEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageLifeCycleEvent.treat() == True
        assert self.systemStockageLifeCycleEvent.processed == True
        assert self.systemStockageLifeCycleEvent.untreat() == True
        assert self.systemStockageLifeCycleEvent.processed == False

        assert self.systemStockageLifeCycleEvent.lock() == True
        assert self.systemStockageLifeCycleEvent.set_target_from_instance(source) == False
        assert self.systemStockageLifeCycleEvent.update({"targetId": 1}) == False
        assert self.systemStockageLifeCycleEvent.unlock() == True
        assert self.systemStockageLifeCycleEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageLifeCycleEvent
        except SystemStockageLifeCycleEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageLifeCycleEvent
        with self.assertRaises(FolderLifeCycleEvent):
            raise self.systemStockageLifeCycleEvent
        with self.assertRaises(FolderEvent):
            raise self.systemStockageLifeCycleEvent
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.systemStockageLifeCycleEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageLifeCycleEvent
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemStockageLifeCycleEvent
        with self.assertRaises(ClassEvent):
            raise self.systemStockageLifeCycleEvent
        with self.assertRaises(Event):
            raise self.systemStockageLifeCycleEvent
        with self.assertRaises(Exception):
            raise self.systemStockageLifeCycleEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageLifeCycleEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageLifeCycleEvent.__init_from_bytes__(received.to_bytes())
                received = SystemStockageLifeCycleEvent.__init_from_json__(received.to_json())

        assert received == self.systemStockageLifeCycleEvent
        assert received.checksum == self.systemStockageLifeCycleEvent.checksum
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

        target = SystemStockageLifeCycleEvent(readOnly=False)
        assert target.from_bytes(self.systemStockageLifeCycleEvent.to_bytes()) == True
        assert target == self.systemStockageLifeCycleEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageLifeCycleEvent.to_dict()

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
            alteredSystemStockageLifeCycleEvent = SystemStockageLifeCycleEvent(readOnly=False)
            assert alteredSystemStockageLifeCycleEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageLifeCycleEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageLifeCycleEvent.clone(readOnly=False)
        assert clone != self.systemStockageLifeCycleEvent

        clone._uuid = self.systemStockageLifeCycleEvent.uuid
        clone._instantiationDatetime = self.systemStockageLifeCycleEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageLifeCycleEvent.lastModificationDatetime
        assert clone == self.systemStockageLifeCycleEvent
        assert self.systemStockageLifeCycleEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageLifeCycleEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageLifeCycleEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageLifeCycleEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageLifeCycleEvent.to_dict()) == True
        assert target.checksum == self.systemStockageLifeCycleEvent.checksum
