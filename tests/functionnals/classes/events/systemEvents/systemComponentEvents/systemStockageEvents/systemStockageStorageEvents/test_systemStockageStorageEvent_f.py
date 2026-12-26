"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageStorageEvent import *

class Test_systemStockageStorageEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageStorageEvent

            attribute:
                systemStockageStorageEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageStorageEvent(self, readOnly: bool = False):
        return SystemStockageStorageEvent(
            id=1,
            storageName="test storage",
            storageAction="saved",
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
            eventType="systemStockageStorageEvent",
            event="system stockage storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageStorageEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageStorageEvent",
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
            self.systemStockageStorageEvent = self.build_systemStockageStorageEvent()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageStorageEvent.set_target_from_instance(source) == True
        assert self.systemStockageStorageEvent.targetId == 55
        assert self.systemStockageStorageEvent.targetClassUuid == source.uuid
        assert self.systemStockageStorageEvent.targetComponentName == source.componentName
        assert self.systemStockageStorageEvent.targetComponentType == source.componentType
        assert self.systemStockageStorageEvent.targetSystemId == source.systemId
        assert self.systemStockageStorageEvent.targetFolderPath == source.folderPath
        assert self.systemStockageStorageEvent.targetFolderName == source.folderName
        assert self.systemStockageStorageEvent.targetFolderSize == source.folderSize
        assert self.systemStockageStorageEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageStorageEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageStorageEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageStorageEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageStorageEvent.treat() == True
        assert self.systemStockageStorageEvent.processed == True
        assert self.systemStockageStorageEvent.untreat() == True
        assert self.systemStockageStorageEvent.processed == False

        assert self.systemStockageStorageEvent.lock() == True
        assert self.systemStockageStorageEvent.set_target_from_instance(source) == False
        assert self.systemStockageStorageEvent.update({"targetId": 1}) == False
        assert self.systemStockageStorageEvent.unlock() == True
        assert self.systemStockageStorageEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageStorageEvent
        except SystemStockageStorageEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageStorageEvent
        with self.assertRaises(FolderStorageEvent):
            raise self.systemStockageStorageEvent
        with self.assertRaises(FolderEvent):
            raise self.systemStockageStorageEvent
        with self.assertRaises(SystemComponentStorageEvent):
            raise self.systemStockageStorageEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageStorageEvent
        with self.assertRaises(ClassStorageEvent):
            raise self.systemStockageStorageEvent
        with self.assertRaises(ClassEvent):
            raise self.systemStockageStorageEvent
        with self.assertRaises(Event):
            raise self.systemStockageStorageEvent
        with self.assertRaises(Exception):
            raise self.systemStockageStorageEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageStorageEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageStorageEvent.__init_from_bytes__(received.to_bytes())
                received = SystemStockageStorageEvent.__init_from_json__(received.to_json())

        assert received == self.systemStockageStorageEvent
        assert received.checksum == self.systemStockageStorageEvent.checksum
        assert received.storageName == "test storage"
        assert received.storageAction == "saved"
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

        target = SystemStockageStorageEvent(readOnly=False)
        assert target.from_bytes(self.systemStockageStorageEvent.to_bytes()) == True
        assert target == self.systemStockageStorageEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageStorageEvent.to_dict()

        for key, alteredValue in [
            ("storageName", "new storage"),
            ("storageAction", "loaded"),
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
            alteredSystemStockageStorageEvent = SystemStockageStorageEvent(readOnly=False)
            assert alteredSystemStockageStorageEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageStorageEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageStorageEvent.clone(readOnly=False)
        assert clone != self.systemStockageStorageEvent

        clone._uuid = self.systemStockageStorageEvent.uuid
        clone._instantiationDatetime = self.systemStockageStorageEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageStorageEvent.lastModificationDatetime
        assert clone == self.systemStockageStorageEvent
        assert self.systemStockageStorageEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageStorageEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageStorageEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageStorageEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageStorageEvent.to_dict()) == True
        assert target.checksum == self.systemStockageStorageEvent.checksum
