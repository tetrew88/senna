"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageComparisonEvents.systemStockageComparisonEvent import *

class Test_systemStockageComparisonEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageComparisonEvent

            attribute:
                systemStockageComparisonEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageComparisonEvent(self, readOnly: bool = False):
        return SystemStockageComparisonEvent(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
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
            eventType="systemStockageComparisonEvent",
            event="system stockage comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageComparisonEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageComparisonEvent",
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
            self.systemStockageComparisonEvent = self.build_systemStockageComparisonEvent()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageComparisonEvent.set_target_from_instance(source) == True
        assert self.systemStockageComparisonEvent.targetId == 55
        assert self.systemStockageComparisonEvent.targetClassUuid == source.uuid
        assert self.systemStockageComparisonEvent.targetComponentName == source.componentName
        assert self.systemStockageComparisonEvent.targetComponentType == source.componentType
        assert self.systemStockageComparisonEvent.targetSystemId == source.systemId
        assert self.systemStockageComparisonEvent.targetFolderPath == source.folderPath
        assert self.systemStockageComparisonEvent.targetFolderName == source.folderName
        assert self.systemStockageComparisonEvent.targetFolderSize == source.folderSize
        assert self.systemStockageComparisonEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageComparisonEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageComparisonEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageComparisonEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageComparisonEvent.treat() == True
        assert self.systemStockageComparisonEvent.processed == True
        assert self.systemStockageComparisonEvent.untreat() == True
        assert self.systemStockageComparisonEvent.processed == False

        assert self.systemStockageComparisonEvent.lock() == True
        assert self.systemStockageComparisonEvent.set_target_from_instance(source) == False
        assert self.systemStockageComparisonEvent.update({"targetId": 1}) == False
        assert self.systemStockageComparisonEvent.unlock() == True
        assert self.systemStockageComparisonEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageComparisonEvent
        except SystemStockageComparisonEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageComparisonEvent
        with self.assertRaises(FolderComparisonEvent):
            raise self.systemStockageComparisonEvent
        with self.assertRaises(FolderEvent):
            raise self.systemStockageComparisonEvent
        with self.assertRaises(SystemComponentComparisonEvent):
            raise self.systemStockageComparisonEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageComparisonEvent
        with self.assertRaises(ClassComparisonEvent):
            raise self.systemStockageComparisonEvent
        with self.assertRaises(ClassEvent):
            raise self.systemStockageComparisonEvent
        with self.assertRaises(Event):
            raise self.systemStockageComparisonEvent
        with self.assertRaises(Exception):
            raise self.systemStockageComparisonEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageComparisonEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageComparisonEvent.__init_from_bytes__(received.to_bytes())
                received = SystemStockageComparisonEvent.__init_from_json__(received.to_json())

        assert received == self.systemStockageComparisonEvent
        assert received.checksum == self.systemStockageComparisonEvent.checksum
        assert received.comparedId == 50
        assert received.comparedClassUuid == "test-compared-uuid"
        assert received.comparedClassName == "TestCompared"
        assert received.comparedClassId == 14
        assert received.comparedClassCode == 320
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

        target = SystemStockageComparisonEvent(readOnly=False)
        assert target.from_bytes(self.systemStockageComparisonEvent.to_bytes()) == True
        assert target == self.systemStockageComparisonEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageComparisonEvent.to_dict()

        for key, alteredValue in [
            ("comparedId", 51),
            ("comparedClassUuid", "new-compared-uuid"),
            ("comparedClassName", "NewCompared"),
            ("comparedClassId", 15),
            ("comparedClassCode", 321),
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
            alteredSystemStockageComparisonEvent = SystemStockageComparisonEvent(readOnly=False)
            assert alteredSystemStockageComparisonEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageComparisonEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageComparisonEvent.clone(readOnly=False)
        assert clone != self.systemStockageComparisonEvent

        clone._uuid = self.systemStockageComparisonEvent.uuid
        clone._instantiationDatetime = self.systemStockageComparisonEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageComparisonEvent.lastModificationDatetime
        assert clone == self.systemStockageComparisonEvent
        assert self.systemStockageComparisonEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageComparisonEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageComparisonEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageComparisonEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageComparisonEvent.to_dict()) == True
        assert target.checksum == self.systemStockageComparisonEvent.checksum
