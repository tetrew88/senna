"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageLoaded import *

class Test_systemStockageLoaded_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageLoaded

            attribute:
                systemStockageLoaded: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageLoaded(self, readOnly: bool = False):
        return SystemStockageLoaded(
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
            eventType="systemStockageLoaded",
            event="system stockage loaded",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageLoaded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageLoaded",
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
            self.systemStockageLoaded = self.build_systemStockageLoaded()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageLoaded.set_target_from_instance(source) == True
        assert self.systemStockageLoaded.targetId == 55
        assert self.systemStockageLoaded.targetClassUuid == source.uuid
        assert self.systemStockageLoaded.targetComponentName == source.componentName
        assert self.systemStockageLoaded.targetComponentType == source.componentType
        assert self.systemStockageLoaded.targetSystemId == source.systemId
        assert self.systemStockageLoaded.targetFolderPath == source.folderPath
        assert self.systemStockageLoaded.targetFolderName == source.folderName
        assert self.systemStockageLoaded.targetFolderSize == source.folderSize
        assert self.systemStockageLoaded.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageLoaded.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageLoaded.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageLoaded.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageLoaded.treat() == True
        assert self.systemStockageLoaded.processed == True
        assert self.systemStockageLoaded.untreat() == True
        assert self.systemStockageLoaded.processed == False

        assert self.systemStockageLoaded.lock() == True
        assert self.systemStockageLoaded.set_target_from_instance(source) == False
        assert self.systemStockageLoaded.update({"targetId": 1}) == False
        assert self.systemStockageLoaded.unlock() == True
        assert self.systemStockageLoaded.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageLoaded
        except SystemStockageLoaded as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageStorageEvent):
            raise self.systemStockageLoaded
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageLoaded
        with self.assertRaises(FolderLoaded):
            raise self.systemStockageLoaded
        with self.assertRaises(FolderStorageEvent):
            raise self.systemStockageLoaded
        with self.assertRaises(FolderEvent):
            raise self.systemStockageLoaded
        with self.assertRaises(SystemComponentLoaded):
            raise self.systemStockageLoaded
        with self.assertRaises(SystemComponentStorageEvent):
            raise self.systemStockageLoaded
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageLoaded
        with self.assertRaises(ClassStorageEvent):
            raise self.systemStockageLoaded
        with self.assertRaises(ClassEvent):
            raise self.systemStockageLoaded
        with self.assertRaises(Event):
            raise self.systemStockageLoaded
        with self.assertRaises(Exception):
            raise self.systemStockageLoaded

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageLoaded

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageLoaded.__init_from_bytes__(received.to_bytes())
                received = SystemStockageLoaded.__init_from_json__(received.to_json())

        assert received == self.systemStockageLoaded
        assert received.checksum == self.systemStockageLoaded.checksum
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

        target = SystemStockageLoaded(readOnly=False)
        assert target.from_bytes(self.systemStockageLoaded.to_bytes()) == True
        assert target == self.systemStockageLoaded

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageLoaded.to_dict()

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
            alteredSystemStockageLoaded = SystemStockageLoaded(readOnly=False)
            assert alteredSystemStockageLoaded.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageLoaded.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageLoaded.clone(readOnly=False)
        assert clone != self.systemStockageLoaded

        clone._uuid = self.systemStockageLoaded.uuid
        clone._instantiationDatetime = self.systemStockageLoaded.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageLoaded.lastModificationDatetime
        assert clone == self.systemStockageLoaded
        assert self.systemStockageLoaded.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageLoaded.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageLoaded(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageLoaded.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageLoaded.to_dict()) == True
        assert target.checksum == self.systemStockageLoaded.checksum
